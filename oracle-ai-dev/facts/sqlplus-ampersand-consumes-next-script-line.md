---
topic: sqlplus-ampersand-consumes-next-script-line
---
- [gotcha] In SQL*Plus, an ampersand (&) inside a value returned by a query (e.g. an Oracle-folded identifier printed back by a script) triggers substitution-variable prompting mid-run, which consumes the NEXT LINE of the script as the substitution value and executes whatever statement follows as if the user had typed it. Because substitution happens before SQL parsing, neither alternate literal quoting (q'[...]') nor escaping inside the literal prevents it — SET DEFINE OFF is the only guard. #sqlplus #ampersand #substitution (verified: 2026-08-12)
