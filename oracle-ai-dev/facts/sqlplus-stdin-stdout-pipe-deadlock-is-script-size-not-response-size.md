---
topic: sqlplus-stdin-stdout-pipe-deadlock-is-script-size-not-response-size
---
- [gotcha] A subprocess wrapper around sqlplus that writes the whole script to stdin before reading stdout can deadlock, but the trigger is SCRIPT size, not response size: a large query RESPONSE never blocks the writer, but a large SCRIPT does, because the OS pipe buffer fills while sqlplus is still consuming stdin and nothing is draining stdout yet. Measured against a live `docker exec sqlplus` session: a 444 KB script completes normally; a 592 KB script hangs forever after exactly one pipe-buffer's worth is read. Fix: write stdin on its own thread instead of sequentially before reading stdout. #sqlplus #pipe-deadlock #subprocess (verified: 2026-08-12)
