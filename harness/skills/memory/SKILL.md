---
name: memory
description: >
  Use this skill to remember facts across turns and sessions. Reads and writes a
  persistent memory.md file on disk. Activate it when the user says "remember",
  "what did I tell you", or when continuity across sessions matters.
---

# Memory Skill (filesystem-backed)

This skill turns the **filesystem into long-term memory**. Instead of keeping
everything in the context window (which resets), you persist it to `memory.md`.

## Tools bundled with this skill

- `mem_write "<fact>"`  → appends a timestamped fact to memory.md
- `mem_read`            → returns the whole memory file

(See `mem_cli.py` in this folder — it's a tiny CLI you run as a subprocess.)

## When to use

- **Write** whenever the user states a durable preference or fact.
- **Read** at the start of a task to reload what you already know.

## Why a skill, not RAG

The memory file is short and every line matters — loading the whole thing (skill)
never misses a fact, whereas top-k retrieval (RAG) might drop the one that counts.
