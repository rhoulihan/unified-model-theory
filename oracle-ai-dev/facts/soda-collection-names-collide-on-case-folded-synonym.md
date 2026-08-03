---
topic: soda-collection-names-collide-on-case-folded-synonym
---
- [gotcha] Oracle SODA creates two objects per collection: a case-preserved quoted backing table, and a case-FOLDED (uppercased) PUBLIC synonym pointing at it. Two collections whose names differ only by case (e.g. 'Widgets' and 'widgets') cannot coexist: the second CREATE COLLECTION succeeds at the table level but fails at the synonym level with ORA-00955 ('name is already used by an existing object'), because both names fold to the same synonym. USER_OBJECTS also returns both folded and case-preserved identifiers in the same OBJECT_NAME column of one result set, so no per-column case-folding rule can be applied uniformly when reading names back from it. #soda #case-folding #ora-00955 #synonym (verified: 2026-08-12)
