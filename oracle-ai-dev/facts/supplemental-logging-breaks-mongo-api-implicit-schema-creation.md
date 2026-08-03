---
topic: supplemental-logging-breaks-mongo-api-implicit-schema-creation
---
- [gotcha] On an Oracle database with schema-level supplemental logging enabled, the Mongo API's implicit schema/database creation fails with ORA-00600 [kklmSchLevelSuplog:usr] from XDB.DBMS_SODA_ADMIN instead of creating the schema. GoldenGate replication targets commonly carry schema-level supplemental logging, so pre-create target schemas explicitly rather than relying on implicit creation when migrating onto such a target. #mongodb-api #ora-00600 #supplemental-logging #goldengate #migration (verified: 2026-08-13)
