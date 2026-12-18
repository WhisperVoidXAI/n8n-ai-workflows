import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from validate_workflows import mermaid, validate  # noqa: E402

WORKFLOWS = sorted((ROOT / "workflows").glob("*/*.json"))


@pytest.mark.parametrize("path", WORKFLOWS, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_workflow_is_valid_and_documented(path):
    assert validate(path) == []
    assert (path.parent / "README.md").is_file()
    assert mermaid(path).startswith("flowchart LR")


def test_all_workflows_have_unique_names():
    names = [json.loads(p.read_text(encoding="utf-8"))["name"] for p in WORKFLOWS]
    assert len(WORKFLOWS) == 7 and len(set(names)) == len(names)


@pytest.fixture
def sample():
    return json.loads((ROOT / "workflows/06-telegram-resume-screener/workflow.json").read_text(encoding="utf-8"))


def check(tmp_path, wf):
    path = tmp_path / "wf.json"
    path.write_text(json.dumps(wf), encoding="utf-8")
    return validate(path)


@pytest.mark.parametrize("mutate, expected", [
    (lambda wf: wf["nodes"].append(copy.deepcopy(wf["nodes"][1])), "duplicate node name"),
    (lambda wf: wf["connections"]["Screen CV"]["main"][0].append({"node": "Ghost", "type": "main", "index": 0}),
     "unknown node 'Ghost'"),
    (lambda wf: wf["nodes"][2]["parameters"].update(message="={{ $('Missing').item.json.x }}"), "$('Missing')"),
    (lambda wf: wf["connections"].pop("Parse screening result"), "not connected"),
    (lambda wf: wf["nodes"][2]["parameters"].update(sendTo="someone@gmail.com"), "real email address"),
    (lambda wf: wf["nodes"][2]["parameters"].update(url="https://api.telegram.org/bot1234567890:AAFakeTokenForTestsOnly0000000000000/x"),
     "Telegram bot token"),
    (lambda wf: wf["nodes"][0].update(credentials={"telegramApi": {"id": "x", "name": "y"}}), "credential"),
])  # fmt: skip
def test_validator_catches_problems(tmp_path, sample, mutate, expected):
    mutate(sample)
    assert any(expected in e for e in check(tmp_path, sample))
