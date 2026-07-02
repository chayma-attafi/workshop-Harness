#!/usr/bin/env python3
"""
mem_cli.py — a tiny tool bundled with the `memory` skill.
Demonstrates: you can't bundle an MCP server inside a skill, but you CAN bundle
a small CLI and tell the agent to call it.

Usage:
    python mem_cli.py write "user prefers dark mode"
    python mem_cli.py read
"""
import sys, datetime, pathlib

MEM = pathlib.Path("/tmp/agent_fs/memory.md")
MEM.parent.mkdir(parents=True, exist_ok=True)

def write(fact):
    ts = datetime.datetime.now().isoformat(timespec="seconds")
    with MEM.open("a") as f:
        f.write(f"- [{ts}] {fact}\n")
    print(f"remembered: {fact}")

def read():
    print(MEM.read_text() if MEM.exists() else "(memory empty)")

if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "write":
        write(" ".join(sys.argv[2:]))
    elif len(sys.argv) >= 2 and sys.argv[1] == "read":
        read()
    else:
        print(__doc__)
