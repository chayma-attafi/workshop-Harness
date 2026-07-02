#!/usr/bin/env python3
"""Run me first. Verifies the lab environment is ready."""
import os, sys
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parent
ok = True

def check(label, cond, hint=""):
    global ok
    mark = "PASS" if cond else "FAIL"
    print(f"[{mark}] {label}" + (f"  -> {hint}" if not cond and hint else ""))
    if not cond: ok = False

# 1. deps
try:
    import openai; check("openai installed", True)
except ImportError:
    check("openai installed", False, "pip install -r requirements.txt")

try:
    import dotenv; from dotenv import load_dotenv; load_dotenv(dotenv_path=LAB_ROOT / ".env")
    check("python-dotenv installed", True)
except ImportError:
    check("python-dotenv installed", False, "pip install python-dotenv")

# 2. env vars
base = os.environ.get("LLM_BASE_URL")
key  = os.environ.get("LLM_API_KEY")
check("LLM_BASE_URL set", bool(base), "copy .env.example to .env")
check("LLM_API_KEY set", bool(key) and "your" not in (key or "").lower(),
      "put a real key in .env")

# 3. example files present
for relative_path in ["harness.py", "skills/shipping-policy/SKILL.md",
                      "subagents/code-reviewer.md", "hooks/stop_hook.sh",
                      "data/customers_messy.csv"]:
    full_path = LAB_ROOT / relative_path
    check(f"file exists: {relative_path}", full_path.exists())

# 4. live API ping (only if key looks real)
if key and "your" not in key.lower():
    try:
        from openai import OpenAI
        c = OpenAI(base_url=base, api_key=key)
        m = os.environ.get("LLM_MODEL", "mistralai/mistral-large")
        r = c.chat.completions.create(model=m,
            messages=[{"role":"user","content":"reply with the single word: ready"}],
            temperature=0, max_tokens=5)
        check("live API call", "ready" in r.choices[0].message.content.lower(),
              "check model name / key / base_url")
    except Exception as e:
        check("live API call", False, str(e)[:80])
else:
    print("[SKIP] live API call (no real key yet)")

print("\n" + ("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED — fix the FAILs above"))
sys.exit(0 if ok else 1)
