# Agent Harness Lab

A hands-on lab on the **agent harness**: everything around the model that makes
it reliable — context, planner, skills, subagents, filesystem, and hooks.

## Folder structure
```
harness_lab/
├── README.md                     ← you are here
├── .env.example                  ← copy to .env, add ONE provider's key
├── requirements.txt
├── setup_check.py                ← run first: verifies your env works
├── harness.py                    ← shared helpers imported by the notebook
├── Wednesday_Harness_Lab.ipynb   ← the lab (student version)
├── Wednesday_Harness_Lab_SOLUTIONS.ipynb   ← answer key
├── skills/
│   ├── shipping-policy/          ← example SKILL.md + bundled examples.md
│   └── memory/                   ← memory-as-skill + bundled mem_cli.py tool
├── subagents/
│   └── code-reviewer.md          ← example scoped subagent definition
├── planner/
│   └── planner_prompt.md         ← reusable planner prompt + plan-then-act loop
├── hooks/
│   ├── hooks.config.json         ← example pre-hook / stop-hook config
│   └── stop_hook.sh              ← runnable verification hook
├── data/
│   ├── customers_messy.csv       ← for planner + filesystem exercises
│   └── shipping_policy.txt       ← for skills-vs-RAG exercise
└── resources/
    └── RESOURCES.md              ← verified links per harness layer
```

## Setup (5 minutes)
1. `pip install -r requirements.txt`
2. `cp .env.example .env` and fill in ONE provider (NVIDIA with a Mistral model is the default example).
3. `python setup_check.py` — should print `ALL CHECKS PASSED`.
4. Open `Wednesday_Harness_Lab.ipynb` and work top to bottom.

## For instructors
- `Wednesday_Harness_Lab_SOLUTIONS.ipynb` has every exercise solved plus model
  answers to the reflection questions.
- All example files (skills, subagent, hooks) are real and referenced from the
  notebook so students see the actual artifacts, not just inline strings.
