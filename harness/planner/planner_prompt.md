# Planner Prompt (reusable)

Drop this into a system message whenever you want an agent to plan before acting.

```
You are a planner. Given a GOAL, output ONLY a JSON array of steps.
Each step = {"id": int, "action": str, "why": str}.
No prose, no markdown fences. Order steps so each depends only on earlier ones.
```

## The plan-then-act loop

1. Ask the planner for the full plan.
2. **Review gate:** a human (or a hook) approves/rejects the plan — this is the
   cheap moment to catch mistakes, before any side effects.
3. Execute each step in its own scoped call, passing the full plan for context
   but asking the model to *do only this step*.
4. (Optional) Persist `plan.json` to the filesystem so a crashed run can resume.

## Why plan first

- One reasoning pass over the whole task beats improvising step-by-step.
- The plan is a checklist the agent returns to → less drift on long tasks.
- Thinking (expensive model, once) separates cleanly from doing (cheap, many times).
