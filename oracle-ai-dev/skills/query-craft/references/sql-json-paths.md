# SQL/JSON path expressions

Path expressions address into a JSON document. Used by `JSON_VALUE`,
`JSON_QUERY`, `JSON_EXISTS`, and `JSON_TABLE`.

## Basics
- `$` — the whole document; `$.field` — a member; `$.arr[*]` — all array elements.
- Filters: `$.items[*]?(@.qty > 1)` — array elements matching a predicate.
- `JSON_VALUE(data, '$.total' RETURNING NUMBER)` — one scalar, typed.
- `JSON_QUERY(data, '$.items')` — a fragment (array/object).
- `JSON_EXISTS(data, '$.items[*].name?(@ == "Margherita")')` — a predicate.

## Turning arrays into rows
```sql
SELECT j.name, j.qty
FROM order_docs,
     JSON_TABLE(data, '$.items[*]'
       COLUMNS (name PATH '$.name', qty NUMBER PATH '$.qty')) j;
```

## Gotchas
- Dot notation (`d.data.total`) returns VARCHAR2; use `JSON_VALUE ... RETURNING`
  for typed comparisons and indexable predicates.
- Match the indexed path exactly for a multivalue index to be used.

## Sources
- Oracle JSON Developer's Guide (26ai) —
  https://docs.oracle.com/en/database/oracle/oracle-database/26/adjsn/
