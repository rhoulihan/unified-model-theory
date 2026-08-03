---
topic: sqlplus-csv-markup-cannot-render-long
---
- [gotcha] SQL*Plus SET MARKUP CSV cannot render a LONG column (e.g. USER_IND_EXPRESSIONS.COLUMN_EXPRESSION): it opens the quoted CSV field, doubles the inner quotes, and never closes it, silently swallowing every subsequent row in the result set rather than erroring. SET LONG does not fix it, and a LONG value cannot be passed as a function argument to work around it either — the only escape is a PL/SQL block that reads the LONG and prints it with dbms_output. #sqlplus #long-datatype #csv-markup (verified: 2026-08-12)
