# Lua 5.3 Reference Manual — 9 – The Complete Syntax of Lua

> 来源：https://help.qsys.com/Content/Control_Scripting/Lua_5.3_Reference_Manual/9_-_The_Complete_Syntax_of_Lua.htm
> Q-SYS Help 版本：10.5　抓取日期：2026-12-03

Here is the complete syntax of Lua in extended BNF.
As usual in extended BNF,
{A} means 0 or more As,
and [A] means an optional A.
(For operator precedences, see Precedence;
for a description of the terminals
Name, Numeral,
and LiteralString, see Lexical Conventions.)

```
			chunk ::= block

			block ::= {stat} [retstat]

			stat ::=  ';' | 
			varlist '=' explist | 
			functioncall | 
			label | 
			break | 
			goto Name | 
			do block end | 
			while exp do block end | 
			repeat block until exp | 
			if exp then block {elseif exp then block} [else block] end | 
			for Name '=' exp ',' exp [',' exp] do block end | 
			for namelist in explist do block end | 
			function funcname funcbody | 
			local function Name funcbody | 
			local namelist ['=' explist] 

			retstat ::= return [explist] [';']

			label ::= '::' Name '::'

			funcname ::= Name {'.' Name} [':' Name]

			varlist ::= var {',' var}

			var ::=  Name | prefixexp '[' exp ']' | prefixexp '.' Name 

			namelist ::= Name {',' Name}

			explist ::= exp {',' exp}

			exp ::=  nil | false | true | Numeral | LiteralString | '...' | functiondef | 
			prefixexp | tableconstructor | exp binop exp | unop exp 

			prefixexp ::= var | functioncall | '(' exp ')'

			functioncall ::=  prefixexp args | prefixexp ':' Name args 

			args ::=  '(' [explist] ')' | tableconstructor | LiteralString 

			functiondef ::= function funcbody

			funcbody ::= '(' [parlist] ')' block end

			parlist ::= namelist [',' '...'] | '...'

			tableconstructor ::= '{' [fieldlist] '}'

			fieldlist ::= field {fieldsep field} [fieldsep]

			field ::= '[' exp ']' '=' exp | Name '=' exp | exp

			fieldsep ::= ',' | ';'

			binop ::=  '+' | '-' | '*' | '/' | '//' | '^' | '%' | 
			'&' | '~' | '|' | '>>' | '<<' | '..' | 
			'<' | '<=' | '>' | '>=' | '==' | '~=' | 
			and | or

			unop ::= '-' | not | '#' | '~'
```

Last update:
Tue Jun 26 13:27:21 -03 2018
