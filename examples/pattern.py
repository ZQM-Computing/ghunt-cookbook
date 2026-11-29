#!/usr/bin/env python3
"""Flatten a Ghunt profile result into an email/profile record.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"email":"person@example.test","profile":"https://accounts.example.test/u/1"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"email": data.get("email", ""), "profile": data.get("profile", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
