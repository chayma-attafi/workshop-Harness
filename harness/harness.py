"""
harness.py — shared helpers for the Harness Lab.
Everything in the notebook imports from here so students see clean, reusable code.

Usage:
    from harness import chat, load_skill, run_subagent, guarded_call, write_file, read_file
"""
import os, re, json, pathlib

try:
    from dotenv import load_dotenv
    load_dotenv()  # reads .env if present
except ImportError:
    pass

from openai import OpenAI

BASE_URL = os.environ.get("LLM_BASE_URL", "https://integrate.api.nvidia.com/v1")
API_KEY  = os.environ.get("LLM_API_KEY",  "PUT-YOUR-KEY-HERE")
MODEL    = os.environ.get("LLM_MODEL",    "mistralai/mistral-large")

client = OpenAI(base_url=BASE_URL, api_key=API_KEY)

WORKDIR = pathlib.Path(os.environ.get("LAB_WORKDIR", "/tmp/agent_fs"))
WORKDIR.mkdir(parents=True, exist_ok=True)

LAB_ROOT = pathlib.Path(__file__).parent


# ── Inference ────────────────────────────────────────────────
def chat(messages, temperature=0.2, **kw):
    r = client.chat.completions.create(
        model=MODEL, messages=messages, temperature=temperature, **kw
    )
    return r.choices[0].message.content


# ── Skills: progressive disclosure from disk ─────────────────
def load_skill(name):
    """Load a SKILL.md by folder name from skills/<name>/SKILL.md."""
    p = LAB_ROOT / "skills" / name / "SKILL.md"
    return p.read_text()


# ── Filesystem: external memory ──────────────────────────────
def write_file(name, content):
    p = WORKDIR / name
    p.write_text(content)
    return f"wrote {len(content)} chars to {p}"

def read_file(name):
    return (WORKDIR / name).read_text()


# ── Planner: plan before acting ──────────────────────────────
PLANNER_SYS = (
    "You are a planner. Given a GOAL, output ONLY a JSON array of steps. "
    'Each step = {"id": int, "action": str, "why": str}. '
    "No prose, no markdown fences."
)

def make_plan(goal):
    raw = chat(
        [{"role": "system", "content": PLANNER_SYS},
         {"role": "user", "content": f"GOAL: {goal}"}],
        temperature=0,
    ).strip()
    raw = raw.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return json.loads(raw)


# ── Subagent: a scoped call = context firewall ───────────────
def run_subagent(system_prompt, task, temperature=0):
    """
    Runs a fully isolated LLM call. Returns ONLY the final line after 'RESULT:'.
    The parent never sees the intermediate reasoning — that's the firewall.
    """
    verbose = chat(
        [{"role": "system", "content": system_prompt + "\nEnd with a line 'RESULT: <answer>'."},
         {"role": "user", "content": task}],
        temperature=temperature,
    )
    return verbose.split("RESULT:")[-1].strip().split("\n")[0]


# ── Hooks: guardrails outside the model's control ────────────
BLOCKLIST = [r"rm\s+-rf", r"drop\s+table", r":\(\)\{", r"mkfs", r"sudo\s+rm"]

def pre_hook(tool_name, args):
    if tool_name == "run_command":
        cmd = args.get("cmd", "")
        for pat in BLOCKLIST:
            if re.search(pat, cmd, re.I):
                return (False, f"BLOCKED by hook: matched /{pat}/")
    return (True, "ok")

def run_command(cmd):
    return f"(pretend) executed: {cmd}"

def guarded_call(tool_name, args):
    allowed, msg = pre_hook(tool_name, args)
    if not allowed:
        return msg
    return run_command(**args)


if __name__ == "__main__":
    print("harness ready ->", BASE_URL, "|", MODEL)
    print("workdir:", WORKDIR)
