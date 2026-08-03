# Duality-view limitations — when to use a SQL view instead

A JSON Relational Duality view is the first choice when relational storage wins
(write-efficient) but the app wants a document API: it gives both, from one truth.
But a duality view's SELECT is restricted so the view stays updatable, so it
**cannot express** some operations. When the projection needs one of those, keep a
**traditional SQL view** as the shape instead — read-only, but full SQL expressiveness.

## Operations a duality view cannot express
A duality view's columns must map to underlying table columns for round-trip
updatability, so these are not allowed in the view definition:
- **`COALESCE`** and other value-substitution/derived expressions.
- Computed/derived columns (`col_a + col_b`, `CASE … END` producing a new value,
  `DECODE`).
- Aggregation / `GROUP BY`, window functions, `DISTINCT`.
- `UNION` / set operators, and many multi-table shapes beyond simple parent/child
  nesting.

## The rule
- **Relational shape wins → lean into a duality view** (keeps the document API over
  write-efficient tables).
- **The projection needs COALESCE / a derived column / aggregation → use a
  traditional SQL view** (read-only) for that query. The optimizer treats
  `sql_view` as its own candidate shape and routes to it when duality can't express
  the query.

## Make the SQL view return documents
A traditional view still gives the app a JSON/document result: **wrap the
projection in `JSON_OBJECT`** (one row → one object) or **`JSON_ARRAYAGG`** (a set
of rows → a JSON array). This keeps the document-shaped output that duality would
have provided, while gaining COALESCE/derived-column/aggregation expressiveness —
the tradeoff is that a plain SQL view is read-only (writes go to the base tables).
```sql
-- read-only, but expresses COALESCE and returns a document
CREATE VIEW order_summary_v AS
SELECT JSON_OBJECT(
         'orderId'    VALUE o.order_id,
         'restaurant' VALUE COALESCE(r.name, 'Unknown'),
         'items'      VALUE (SELECT JSON_ARRAYAGG(JSON_OBJECT('qty' VALUE oi.quantity))
                             FROM order_item oi WHERE oi.order_id = o.order_id)
       ) AS doc
FROM orders o JOIN restaurant r ON r.restaurant_id = o.restaurant_id;
```

## Sources
- Oracle JSON-Relational Duality Developer's Guide (26ai), restrictions —
  https://docs.oracle.com/en/database/oracle/oracle-database/26/jsnvu/
