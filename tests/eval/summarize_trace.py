#!/usr/bin/env python3
"""Summarize a behavioral-eval trace into routing evidence.

Reads a JSONL trace produced by `make eval-claude` (Claude stream-json) or
`make eval-codex` (Codex JSONL), and prints:
  - references read (Claude Read tool calls, or Codex shell `cat` of
    `references/...`)
  - other files read
  - files written (Claude Write/Edit, or Codex `cat > <path>` heredocs)
  - shell commands run (tests, etc.)
  - the agent's final message text (truncated)

Standard-library only. Usage:
    python3 tests/eval/summarize_trace.py build/metrics/.eval-claude.jsonl
    python3 tests/eval/summarize_trace.py build/metrics/.eval-codex.jsonl
"""

import json
import re
import sys
from pathlib import Path

# Codex reads references via shell, either by full path
# (`cat .../references/languages/python.md`) or by `cd .../references` then a
# relative path (`languages/python.md`). Writes use `cat > <path>` heredocs.
_CODEX_REF_FULL_RE = re.compile(r"references/[A-Za-z0-9_/\-]+\.md")
_CODEX_REL_MD_RE = re.compile(r"\b[A-Za-z][A-Za-z0-9_/\-]*\.md\b")
_CODEX_CD_REF_RE = re.compile(r"cd\s+\S*references\b")
_CODEX_WRITE_RE = re.compile(r"cat\s*>\s*([^\s]+)")
_NON_REF_MD = {"spec.md", "skill.md", "readme.md", "changelog.md", "agents.md"}


def extract_refs_from_cmd(cmd):
    """Return reference paths a shell command reads.

    Handles both full-path form (`cat .../references/languages/python.md`) and
    relative form (`cd .../references; cat languages/python.md`), as used by
    Claude (Bash tool) and Codex (command_execution) respectively.
    """
    refs = []
    for m in _CODEX_REF_FULL_RE.finditer(cmd):
        refs.append(m.group(0))
    # Relative form: `cd .../references` makes subsequent `<...>.md` tokens
    # reference reads. Split on each such cd and scan the text that follows.
    if _CODEX_CD_REF_RE.search(cmd):
        for part in _CODEX_CD_REF_RE.split(cmd)[1:]:
            for m in _CODEX_REL_MD_RE.finditer(part):
                tok = m.group(0).lower()
                if tok in _NON_REF_MD:
                    continue
                refs.append("references/" + m.group(0))
    seen = set()
    out = []
    for r in refs:
        if r not in seen:
            seen.add(r)
            out.append(r)
    return out


def walk(obj, fn):
    """Recursively apply fn to every dict in obj; collect non-None results."""
    out = []
    if isinstance(obj, dict):
        r = fn(obj)
        if r is not None:
            out.append(r)
        for v in obj.values():
            out.extend(walk(v, fn))
    elif isinstance(obj, list):
        for v in obj:
            out.extend(walk(v, fn))
    return out


def main(path):
    p = Path(path)
    if not p.exists():
        sys.exit("trace not found: %s" % path)
    tool_uses = []
    results = []
    codex_cmds = []
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            ev = json.loads(line)
        except json.JSONDecodeError:
            continue
        # Claude stream-json tool_use blocks.
        tool_uses.extend(walk(ev, lambda d: d if d.get("type") == "tool_use" else None))
        # Claude final result text.
        if ev.get("type") == "result" and isinstance(ev.get("result"), str):
            results.append(ev["result"])
        # Codex agent messages and command executions.
        if ev.get("type") == "item.completed" and isinstance(ev.get("item"), dict):
            item = ev["item"]
            if item.get("type") == "agent_message" and item.get("text"):
                results.append(item["text"])
            elif item.get("type") == "command_execution" and item.get("command"):
                codex_cmds.append(item["command"])

    ref_reads, other_reads, writes, bash = [], [], [], []
    bash_cmds = []
    seen = set()
    for tu in tool_uses:
        name = tu.get("name", "")
        inp = tu.get("input", {}) or {}
        key = (name, str(inp))
        if key in seen:
            continue
        seen.add(key)
        if name in ("Read", "read_file"):
            fp = inp.get("file_path") or inp.get("path") or ""
            if "references/" in fp.replace("\\", "/"):
                ref_reads.append(fp)
            else:
                other_reads.append(fp)
        elif name in ("Write", "Edit", "MultiEdit", "write_file", "edit_file"):
            fp = inp.get("file_path") or inp.get("path") or ""
            writes.append(fp)
        elif name in ("Bash", "bash", "shell"):
            cmd = inp.get("command") or inp.get("cmd") or ""
            if cmd:
                bash_cmds.append(cmd)

    # Codex command_execution events carry one shell string each.
    bash_cmds.extend(codex_cmds)

    # Both Claude (via Bash) and Codex (via command_execution) may read
    # references through shell `cat`/`sed` and write through `cat > <path>`
    # heredocs. Extract those uniformly from every shell command.
    for cmd in bash_cmds:
        for ref in extract_refs_from_cmd(cmd):
            if ref not in ref_reads:
                ref_reads.append(ref)
        for m in _CODEX_WRITE_RE.finditer(cmd):
            wp = m.group(1)
            if wp not in writes:
                writes.append(wp)
        bash.append(cmd if len(cmd) <= 160 else cmd[:157] + "...")

    print("=== References read (routing evidence) ===")
    for r in ref_reads:
        print(" ", r)
    if not ref_reads:
        print("  (none)")

    print("\n=== Other files read ===")
    for r in other_reads[:20]:
        print(" ", r)
    if len(other_reads) > 20:
        print("  ... (%d more)" % (len(other_reads) - 20))

    print("\n=== Files written ===")
    for w in writes:
        print(" ", w)
    if not writes:
        print("  (none)")

    print("\n=== Bash commands ===")
    for b in bash:
        print("  $", b)

    print("\n=== Final message (truncated) ===")
    final = "\n".join(results).strip()
    print(final[:2000] if final else "(none)")
    if len(final) > 2000:
        print("... (truncated, %d chars total)" % len(final))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "build/metrics/.eval-claude.jsonl")
