"""Static checks for n8n workflow exports.

    python tools/validate_workflows.py            # validate every workflows/**/*.json
    python tools/validate_workflows.py --diagram  # also print a Mermaid diagram per workflow

Checks: valid structure, unique node names/ids, every connection and every $('Node') expression
points to an existing node, exactly one trigger, every node is wired into the flow, and no
secrets, credential ids, instance ids or personal email addresses are committed.
"""

from __future__ import annotations

import json
import re
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECRET_PATTERNS = {
    "Telegram bot token": re.compile(r"(?<!\d)\d{8,10}:[A-Za-z0-9_-]{30,}"),
    "OpenAI-style API key": re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"),
    "Google API key": re.compile(r"\bAIza[0-9A-Za-z_-]{30,}"),
}
EMAIL = re.compile(r"[\w.+-]+@([\w-]+\.)+[A-Za-z]{2,}")
ALLOWED_EMAIL_DOMAINS = ("your-company.com", "example.com")
NODE_REF = re.compile(r"\$\(\s*['\"]([^'\"]+)['\"]\s*\)")


def short_type(node: dict) -> str:
    return node["type"].split(".")[-1]


def is_trigger(node: dict) -> bool:
    return short_type(node).lower().endswith("trigger")


def edges(workflow: dict):
    for src, outputs in workflow.get("connections", {}).items():
        for kind, branches in outputs.items():
            for out_index, branch in enumerate(branches):
                for conn in branch or []:
                    yield src, conn["node"], kind, out_index


def validate(path: Path) -> list[str]:
    raw = path.read_text(encoding="utf-8")
    try:
        wf = json.loads(raw)
    except json.JSONDecodeError as exc:
        return [f"invalid JSON: {exc}"]
    errors = []
    for key in ("name", "nodes", "connections"):
        if key not in wf:
            errors.append(f"missing top-level key '{key}'")
    if errors:
        return errors
    names = [n["name"] for n in wf["nodes"]]
    ids = [n.get("id") for n in wf["nodes"]]
    errors += [f"duplicate node name '{n}'" for n in {n for n in names if names.count(n) > 1}]
    errors += [f"duplicate node id '{i}'" for i in {i for i in ids if i and ids.count(i) > 1}]
    known = set(names)
    for src, dst, _, _ in edges(wf):
        for end in (src, dst):
            if end not in known:
                errors.append(f"connection refers to unknown node '{end}'")
    for ref in set(NODE_REF.findall(raw)):
        if ref not in known:
            errors.append(f"expression refers to unknown node $('{ref}')")
    triggers = [n["name"] for n in wf["nodes"] if is_trigger(n)]
    if len(triggers) != 1:
        errors.append(f"expected exactly one trigger node, found {len(triggers)}")
    else:  # every main-flow node reachable from the trigger; every sub-node attached to a reachable node
        main = {}
        for src, dst, kind, _ in edges(wf):
            if kind == "main":
                main.setdefault(src, []).append(dst)
        reached, queue = set(triggers), deque(triggers)
        while queue:
            for nxt in main.get(queue.popleft(), []):
                if nxt not in reached:
                    reached.add(nxt)
                    queue.append(nxt)
        attached = {src for src, dst, kind, _ in edges(wf) if kind.startswith("ai_") and dst in reached}
        for name in known - reached - attached:
            errors.append(f"node '{name}' is not connected to the flow")
    for label, pattern in SECRET_PATTERNS.items():
        if pattern.search(raw):
            errors.append(f"contains a {label}")
    for match in EMAIL.finditer(raw):
        if not match.group(0).lower().endswith(ALLOWED_EMAIL_DOMAINS):
            errors.append(f"contains a real email address ({match.group(0)}); use a placeholder")
    if any("credentials" in n for n in wf["nodes"]):
        errors.append("contains credential references; strip them before committing")
    if "instanceId" in raw:
        errors.append("contains an n8n instanceId")
    return errors


def mermaid(path: Path) -> str:
    wf = json.loads(path.read_text(encoding="utf-8"))
    ids = {n["name"]: f"n{i}" for i, n in enumerate(wf["nodes"])}
    lines = ["flowchart LR"]
    for n in wf["nodes"]:
        shape = ("([", "])") if is_trigger(n) else ("{{", "}}") if short_type(n) == "if" else ("[", "]")
        lines.append(f'    {ids[n["name"]]}{shape[0]}"{n["name"]}"{shape[1]}')
    for src, dst, kind, out_index in edges(wf):
        src_node = next(n for n in wf["nodes"] if n["name"] == src)
        if kind == "main":
            label = ("|true|" if out_index == 0 else "|false|") if short_type(src_node) == "if" else ""
            lines.append(f"    {ids[src]} -->{label} {ids[dst]}")
        else:
            lines.append(f"    {ids[src]} -.->|{kind.removeprefix('ai_')}| {ids[dst]}")
    return "\n".join(lines)


def main(argv: list[str]) -> int:
    files = sorted((ROOT / "workflows").glob("*/*.json"))
    failed = 0
    for path in files:
        problems = validate(path)
        rel = path.relative_to(ROOT).as_posix()
        print(f"{'FAIL' if problems else 'ok  '} {rel}")
        for p in problems:
            print(f"     - {p}")
        failed += bool(problems)
        if "--diagram" in argv and not problems:
            print(mermaid(path))
    print(f"\n{len(files) - failed}/{len(files)} workflows valid")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
