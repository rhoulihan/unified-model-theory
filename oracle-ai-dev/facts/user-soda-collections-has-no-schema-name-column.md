---
topic: user-soda-collections-has-no-schema-name-column
---
- [gotcha] USER_SODA_COLLECTIONS has no SCHEMA_NAME column, despite that being the obvious name to guess. It is a PUBLIC synonym for XDB.JSON$USER_COLLECTION_METADATA; querying SCHEMA_NAME raises ORA-00904. The real columns are URI_NAME, OBJECT_TYPE, OBJECT_SCHEMA, OBJECT_NAME, CREATED_ON, CREATE_MODE, JSON_DESCRIPTOR — the owning schema is OBJECT_SCHEMA, and JSON_DESCRIPTOR is VARCHAR2(4000), not a CLOB. #soda #user_soda_collections #ora-00904 #data-dictionary (verified: 2026-08-12)
