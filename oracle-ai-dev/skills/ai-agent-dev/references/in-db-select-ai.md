# In-database agents with Select AI

Select AI runs NL2SQL, RAG, and agent workflows inside the database.

## One-time install on Free
The `DBMS_CLOUD` family (which Select AI builds on) is **not preinstalled** on the
Free/on-prem image. Install it once with the scripts shipped with the database
since RU 23.7 (the `enable-select-ai` configurator wraps this), then create an AI
profile pointing at a provider.

## Capabilities (RU-gated)
- NL2SQL (on-prem since 23.7).
- Select AI RAG, feedback, auto object selection, synthetic data, and the
  `DBMS_CLOUD_AI_AGENT` in-database agent framework (23.26.1+).
- Providers: Anthropic, Google, Ollama, OpenAI-compatible, and private LLMs
  (23.26.1+). Encode the RU floor in the skill's version notes.

## Provider profile
Create a profile with `DBMS_CLOUD_AI.CREATE_PROFILE` (credential + model), then
`SELECT AI 'natural language question'`.

## When to prefer client-side
For most app agents, the client-side path (see `client-side.md`) is simpler on
Free. Reach for in-database Select AI when the logic belongs next to the data or
you want NL2SQL inside the DB.

## Oracle Version Notes
Select AI NL2SQL requires 23.7+; the agent framework and most providers require
23.26.1+. Not all features work identically on Free vs Autonomous.

## Sources
- Select AI (DBMS_CLOUD_AI) documentation — https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/select-ai.html
- On-prem/Free install path — RU-gated; verify against your release notes.
