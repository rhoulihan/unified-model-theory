# Copyright (c) 2026 Oracle and/or its affiliates.
"""Healthy is necessary, not sufficient: the login must actually WORK.

The nightly runner exposed a first-boot race the fast local machine never
shows: the container reports healthy while the image's init flow is still
setting ORACLE_PWD, so an immediate system/devpassword login gets ORA-01017.
wait_db_login polls a real login after the healthcheck, treating ORA-01017 as
"still initializing", bounded — and reports the last output when it gives up.
"""

import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tests"))


def test_retries_through_the_first_boot_password_race(monkeypatch):
    import live_helpers
    monkeypatch.setattr(live_helpers.time, "sleep", lambda s: None)
    outs = iter(["ERROR:\nORA-01017: invalid credential; logon denied",
                 "ERROR:\nORA-01017: invalid credential; logon denied",
                 "LOGIN_OK"])
    live_helpers.wait_db_login("db", probe=lambda: next(outs))


def test_gives_up_with_the_last_output_named(monkeypatch):
    import live_helpers
    monkeypatch.setattr(live_helpers.time, "sleep", lambda s: None)
    t = iter(range(0, 10_000, 100))          # fake clock: each check costs 100s
    monkeypatch.setattr(live_helpers.time, "time", lambda: next(t))
    with pytest.raises(AssertionError, match="ORA-01017"):
        live_helpers.wait_db_login("db", timeout=300,
                                   probe=lambda: "ERROR:\nORA-01017: logon denied")
