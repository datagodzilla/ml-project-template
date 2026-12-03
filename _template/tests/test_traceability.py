"""Spec-driven gate: every requirement the plan calls built must be proved by at least one tagged test.

Tag tests with @pytest.mark.req("FR-04") (or a module-level pytestmark). This test reads the requirement
tables in docs/PROJECT_PLAN.md and fails if a built requirement has no test behind it.
"""

import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.req("NFR-07")

ROOT = Path(__file__).resolve().parents[1]
PLAN = (ROOT / "docs" / "PROJECT_PLAN.md").read_text()


def required_ids() -> set[str]:
    ids = set()
    for line in PLAN.splitlines():
        m = re.match(r"^\| (FR-\d+) \|.*\| (Built|Partly)", line)
        if m:
            ids.add(m.group(1))
        n = re.match(r"^\| (NFR-\d+) \|", line)
        if n and "(from Phase" not in line:
            ids.add(n.group(1))
    return ids


def tagged_ids() -> set[str]:
    found = set()
    for path in (ROOT / "tests").glob("test_*.py"):
        for args in re.findall(r"mark\.req\(([^)]*)\)", path.read_text()):
            found.update(re.findall(r"[A-Z]+-\d+", args))
    return found


def test_plan_lists_requirements():
    assert {"FR-01", "FR-05", "NFR-01"} <= required_ids()


def test_every_built_requirement_has_a_test():
    missing = sorted(required_ids() - tagged_ids())
    assert not missing, f"Requirements marked built in the plan with no tagged test: {missing}"
