---
topic: mongo-api-string-length-aggregation-operators-unsupported
---
- [gotcha] Oracle's API for MongoDB does not support the $strLenCP or $strLenBytes aggregation operators, while the rest of the string-operator family works: $toUpper, $substrCP, $concat, $split, $regexMatch, and $trim are all supported. The workaround for string length is $sql with SQL's LENGTH() function. #mongodb-api #aggregation-pipeline #compat-matrix #string-operators (verified: 2026-08-13)
