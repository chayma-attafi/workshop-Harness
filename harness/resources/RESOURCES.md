# Harness Lab — Resources & Links

Curated references for each harness layer. Use these as your go-to when building
real agents after the lab.

## Official Agents docs
- **Agent Skills overview** — https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- **Using Skills with the API** — https://platform.claude.com/docs/en/build-with-claude/skills-guide
- **Extend Claude Code with skills** — https://code.claude.com/docs/en/skills
- **Claude Code hooks** — https://code.claude.com/docs/en/hooks
- **Tool search tool (progressive tool disclosure)** — https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool
- **Memory tool** — https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool

## Skills you can actually install (real, open-source)
- **anthropics/skills** (public skill repo) — https://github.com/anthropics/skills
  - Install into Claude Code: `/plugin marketplace add anthropics/skills`
  - Install one skill via CLI: `npx skills add https://github.com/anthropics/skills --skill claude-api`
- **The Complete Guide to Building Skills for Claude (PDF)** — https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf
- **Agent Skills open standard** — https://agentskills.io

## Learning / courses
- **Anthropic Academy** (Skills, Subagents, MCP, Claude Code courses) — https://anthropic.skilljar.com
- **anthropics/courses** (Jupyter notebooks) — https://github.com/anthropics/courses

## Concepts behind the harness
- **Harness Engineering for Coding Agents** (HumanLayer) — https://www.humanlayer.dev/blog/skill-issue-harness-engineering-for-coding-agents
- **Writing a good CLAUDE.md** — https://www.humanlayer.dev/blog/writing-a-good-claude-md
- **12-Factor Agents** (context engineering) — https://github.com/humanlayer/12-factor-agents
- **Context Rot research** (Chroma) — https://research.trychroma.com/context-rot

## SAFETY — read before installing any third-party skill
Skills can execute arbitrary code on your machine. Only install skills you wrote
yourself or got from Anthropic. Audit every bundled file (SKILL.md, scripts,
resources) before use — malicious skills have been found in public registries.

---

## Layer → resource cheat sheet
| Harness layer | Start here |
|---|---|
| CLAUDE.md / AGENTS.md | Writing a good CLAUDE.md (HumanLayer) |
| Planner | 12-Factor Agents |
| Skills | Agent Skills overview + anthropics/skills |
| Subagents | Claude Code skills doc (subagent execution) |
| Filesystem / Memory | Memory tool doc |
| Hooks | Claude Code hooks doc |
| Back-pressure | Harness Engineering post |
