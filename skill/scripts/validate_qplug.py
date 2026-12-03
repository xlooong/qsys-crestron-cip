#!/usr/bin/env python3
"""
Q-SYS qplug 验证脚本 (v2)
用法:
    python validate_qplug.py <path-to.qplug>
    python validate_qplug.py --dir <plugins-folder>        # 批量 + 跨文件 Id 冲突检查

检查项:
  1. 括号匹配
  2. 必填函数 (GetProperties/GetControls/GetPages/GetControlLayout)
  3. GetPages 返回格式
  4. Knob 是否带 ControlUnit="Integer"
  5. UserPin=false 却写了 PinStyle (warning)
  6. PluginInfo 块完整性 (Id/Name/Version/Author)
  7. PluginInfo.Version 是否 x.y.z 格式
  8. PluginInfo.Id 是否为合法 GUID
  9. Id 与同目录其他 qplug 冲突 (pitfalls #20, 致命)
 10. Notes 中英双语是否存在 (warning)
 11. 控件/引脚名是否含汉字 (warning)
"""
import sys
import os
import re
import glob

# ---------- 原有关卡 ----------

def check_brackets(content):
    errors = []
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    line = 1
    col = 0
    in_string = False
    string_char = None
    in_comment = False

    for i, ch in enumerate(content):
        if ch == '\n':
            line += 1
            col = 0
            continue
        col += 1

        if in_comment:
            if ch == '\n':
                in_comment = False
            continue

        if in_string:
            if ch == '\\':
                continue
            if ch == string_char:
                in_string = False
            continue

        if ch == '-' and i + 1 < len(content) and content[i + 1] == '-':
            in_comment = True
            continue
        if ch in ('"', "'"):
            in_string = True
            string_char = ch
            continue

        if ch in '([{':
            stack.append((ch, line, col))
        elif ch in ')]}':
            if not stack:
                errors.append("Line %d: unexpected '%s'" % (line, ch))
            else:
                open_ch, open_line, open_col = stack.pop()
                if open_ch != pairs[ch]:
                    errors.append("Line %d: '%s' does not match '%s' at line %d"
                                  % (line, ch, open_ch, open_line))

    for ch, line, col in stack:
        errors.append("Line %d: unclosed '%s'" % (line, ch))
    return errors


def check_required_functions(content):
    """真正的必填函数。GetPages 可省略（单页/纯逻辑插件常见），只在存在时校格式"""
    required = ['GetProperties', 'GetControls', 'GetControlLayout']
    errors = []
    for func in required:
        if not re.search(r'function\s+%s\s*\(' % func, content):
            errors.append("Missing required function: %s()" % func)
    return errors


def check_getpages_presence(content):
    """GetPages 缺失 → warning（不算致命）"""
    warns = []
    if not re.search(r'function\s+GetPages\s*\(', content):
        warns.append("GetPages() not defined - allowed for single-page/logic-only plugins; "
                     "Designer will show a default page")
    return warns


def check_getpages_format(content):
    errors = []
    m = re.search(r'function\s+GetPages\s*\([^)]*\)\s*(.*?)\s*end\s*(?=\nfunction|\Z)',
                  content, re.DOTALL)
    if m:
        body = m.group(1)
        if not re.search(r'\{\s*name\s*=', body):
            errors.append("GetPages may return string array instead of {name=...} table array")
        if re.search(r'return\s*\{\s*"[^"]+"', body):
            errors.append("GetPages returns string array - must be {name='...'} table array")
    return errors


def check_knob_controlunit(content):
    """Knob 缺 ControlUnit → warning（只影响外部引脚，不影响加载）"""
    warns = []
    knob_pattern = r'\{\s*Name\s*=\s*"([^"]+)"[^}]*ControlType\s*=\s*"Knob"[^}]*\}'
    for m in re.finditer(knob_pattern, content, re.DOTALL):
        if 'ControlUnit' not in m.group(0):
            warns.append("Knob '%s' missing ControlUnit='Integer' - external pin won't appear"
                         % m.group(1))
    return warns


def check_userpin_pinstyle(content):
    warnings = []
    pattern = r'\{\s*Name\s*=\s*"([^"]+)"[^}]*UserPin\s*=\s*false[^}]*PinStyle[^}]*\}'
    for m in re.finditer(pattern, content, re.DOTALL):
        warnings.append("Control '%s': UserPin=false but PinStyle set - pin may still appear"
                        % m.group(1))
    return warnings

# ---------- v2 新增关卡 ----------

GUID_RE = re.compile(r'^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-'
                     r'[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$')
VERSION_RE = re.compile(r'^\d+\.\d+\.\d+$')
CJK_RE = re.compile(r'[\u3400-\u4dbf\u4e00-\u9fff]')


def _plugininfo_block(content):
    """抽出 PluginInfo = { ... } 块（支持跨行，按花括号配平）"""
    m = re.search(r'PluginInfo\s*=\s*\{', content)
    if not m:
        return None
    start = m.end() - 1
    depth = 0
    i = start
    in_str = False
    sc = None
    while i < len(content):
        ch = content[i]
        if in_str:
            if ch == '\\':
                i += 2
                continue
            if ch == sc:
                in_str = False
        else:
            if ch in ('"', "'"):
                in_str = True
                sc = ch
            elif ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
                if depth == 0:
                    return content[m.start():i + 1]
        i += 1
    return content[m.start():]


def parse_plugininfo(content):
    """返回 dict: Id/Name/Version/Author（可能缺键）"""
    block = _plugininfo_block(content)
    info = {}
    if not block:
        return info
    for key in ('Id', 'Name', 'Version', 'Author'):
        mm = re.search(r'%s\s*=\s*"([^"]*)"' % key, block)
        if mm:
            info[key] = mm.group(1)
    return info


def check_plugininfo(content):
    """返回 (errors, warnings, info)
    errors  = 会导致加载失败/违反项目硬规范
    warnings= Q-SYS 合法但不合本项目约定的写法（第三方插件常见）
    """
    errors = []
    warns = []
    info = parse_plugininfo(content)
    if not info:
        errors.append("PluginInfo block not found")
        return errors, warns, info

    for key in ('Id', 'Name', 'Version'):
        if not info.get(key):
            errors.append("PluginInfo.%s is missing or empty" % key)

    pid = info.get('Id')
    if pid and not GUID_RE.match(pid):
        warns.append("PluginInfo.Id '%s' is not a GUID - Q-SYS accepts it, but a plain text id "
                     "risks collision; recommend [guid]::NewGuid().ToString()" % pid)

    ver = info.get('Version')
    if ver and not VERSION_RE.match(ver):
        warns.append("PluginInfo.Version '%s' is not x.y.z - Q-SYS accepts it, but 3-part "
                     "versioning is the project convention" % ver)

    if not info.get('Author'):
        warns.append("PluginInfo.Author is missing (project convention: longwang)")
    return errors, warns, info


def check_id_conflict(filepath, plugin_id):
    """扫同目录所有 .qplug，检查 Id 是否被别的文件占用（pitfalls #20，致命）"""
    conflicts = []
    if not plugin_id:
        return conflicts
    folder = os.path.dirname(os.path.abspath(filepath))
    me = os.path.basename(filepath).lower()
    for p in glob.glob(os.path.join(folder, '*.qplug')):
        if os.path.basename(p).lower() == me:
            continue
        try:
            with open(p, 'r', encoding='utf-8', errors='replace') as f:
                other = f.read()
        except Exception:
            continue
        info = parse_plugininfo(other)
        if info.get('Id') == plugin_id:
            conflicts.append("PluginInfo.Id duplicated with '%s' - the whole plugin "
                             "category may disappear" % os.path.basename(p))
    return conflicts


def check_notes_bilingual(content, info):
    """Notes 中英双语：要求同时有中文字符与英文说明（warning）"""
    warnings = []
    has_cjk = bool(CJK_RE.search(content))
    # 英文说明的存在性：除去中文字符后仍有较长的拉丁词句
    latin_words = re.findall(r'[A-Za-z]{3,}', content)
    has_en = len(latin_words) >= 20

    if not has_cjk:
        warnings.append("No Chinese text found - Notes should be bilingual (CN+EN)")
    if not has_en:
        warnings.append("Little English prose found - Notes should be bilingual (CN+EN)")
    if has_cjk and has_en:
        # 粗查 Notes 关键词是否出现，提示人工确认
        if not re.search(r'Notes|NOTE|说明', content):
            warnings.append("Bilingual text exists but no 'Notes' marker found - "
                            "confirm the bottom Notes block is present")
    return warnings


def check_pin_names(content):
    """控件/引脚名不应含汉字（用户规范：ControlPin 严禁汉字）"""
    warnings = []
    for m in re.finditer(r'Name\s*=\s*"([^"]+)"', content):
        name = m.group(1)
        if CJK_RE.search(name):
            warnings.append("Control name contains Chinese characters: '%s' "
                            "(control pins must stay English)" % name)
    # 去重
    seen = set()
    out = []
    for w in warnings:
        if w not in seen:
            seen.add(w)
            out.append(w)
    return out


# ---------- 主流程 ----------

def validate_one(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()

    print("Validating: %s" % filepath)
    print("Size: %d bytes, %d lines" % (len(content), content.count('\n') + 1))
    print("=" * 60)

    all_ok = True

    errors = check_brackets(content)
    if errors:
        all_ok = False
        print("\n[BRACKET ERRORS]")
        for e in errors:
            print("  " + e)
    else:
        print("  [OK] Bracket matching")

    errors = check_required_functions(content)
    if errors:
        all_ok = False
        print("\n[MISSING FUNCTIONS]")
        for e in errors:
            print("  " + e)
    else:
        print("  [OK] Required functions present")

    errors = check_getpages_format(content)
    if errors:
        all_ok = False
        print("\n[GETPAGES FORMAT]")
        for e in errors:
            print("  " + e)
    else:
        print("  [OK] GetPages format")

    knob_warns = check_knob_controlunit(content)
    if knob_warns:
        print("  [WARN] Knob ControlUnit (see warnings)")
    else:
        print("  [OK] Knob ControlUnit")

    # PluginInfo
    errors, pinfo_warns, info = check_plugininfo(content)
    if errors:
        all_ok = False
        print("\n[PLUGININFO]")
        for e in errors:
            print("  " + e)
    else:
        print("  [OK] PluginInfo (Id/Name/Version)")

    # Id 冲突（扫同目录；pitfalls #20，致命）
    conflicts = check_id_conflict(filepath, info.get('Id'))
    conflicts = list(dict.fromkeys(conflicts))
    if conflicts:
        all_ok = False
        print("\n[ID CONFLICT]")
        for e in conflicts:
            print("  " + e)
    else:
        print("  [OK] PluginInfo.Id unique in folder")

    # 警告类
    warns = []
    warns += pinfo_warns
    warns += knob_warns
    warns += check_getpages_presence(content)
    warns += check_userpin_pinstyle(content)
    warns += check_notes_bilingual(content, info)
    warns += check_pin_names(content)
    if warns:
        print("\n[WARNINGS]")
        for w in warns:
            print("  " + w)

    print("\n" + "=" * 60)
    if all_ok:
        print("RESULT: ALL CHECKS PASSED")
    else:
        print("RESULT: ERRORS FOUND - please fix above issues")
    return all_ok


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python validate_qplug.py <path-to.qplug>")
        print("  python validate_qplug.py --dir <plugins-folder>")
        sys.exit(1)

    if sys.argv[1] == '--dir':
        folder = sys.argv[2] if len(sys.argv) > 2 else '.'
        files = sorted(glob.glob(os.path.join(folder, '*.qplug')))
        if not files:
            print("No .qplug files found in %s" % folder)
            sys.exit(1)
        # 每个文件内部都会扫同目录做 Id 冲突判定，此处无需再建全量表
        results = []
        for p in files:
            ok = validate_one(p)
            results.append((p, ok))
            print("")
        bad = [p for p, ok in results if not ok]
        print("#" * 60)
        print("SUMMARY: %d file(s), %d passed, %d failed" % (len(files), len(files) - len(bad), len(bad)))
        if bad:
            print("Failed:")
            for p in bad:
                print("  " + os.path.basename(p))
            sys.exit(1)
        return

    ok = validate_one(sys.argv[1])
    if not ok:
        sys.exit(1)


if __name__ == '__main__':
    main()
