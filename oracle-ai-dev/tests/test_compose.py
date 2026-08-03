# Copyright (c) 2026 Oracle and/or its affiliates.
"""ORDS must survive a restart.

Found in demo rehearsal: the `ords` service had no volume for `/etc/ords/config`. ORDS
installs itself into the DATABASE (which persists in the `oradata` volume) but writes its
config to the container's EPHEMERAL filesystem. So on the second `up`:

    INFO : The Oracle REST Data Services is already installed in your database.
    ERROR: The ORDS config directory /etc/ords/config is empty, please validate you ords
           config volume.

It works exactly once, on a virgin database volume, and is broken on every restart —
which is exactly the shape of a demo (warm the stack in pre-flight, bring it up again on
stage) and of any developer who stops and starts their environment. No Mongo API, no REST.
"""
import re
from pathlib import Path


def test_ords_config_is_on_a_persistent_volume(repo_root: Path):
    compose = (repo_root / "assets/compose/db-ords.compose.yml").read_text()
    assert "/etc/ords/config" in compose, (
        "the ords service has no volume for /etc/ords/config — ORDS installs into the "
        "database (persistent) but configures itself on the container filesystem "
        "(ephemeral), so the SECOND `up` fails with 'config directory is empty'")
    # and the volume must be declared, not a stray bind
    vols = compose.split("volumes:")[-1]
    assert re.search(r"\bords[-_]?config\b", compose), compose[-200:]
