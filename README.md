<div align="center">

<img src="docs/cover.png" alt="From one analyst to a coordinated swarm — five Jira tickets, five multi-agent patterns" />

# Multi-Agent Finance Patterns

**Five Jira tickets · Five orchestration patterns · One honest verdict**

*An interactive executive dashboard demonstrating multi-agent AI architectures for financial workflows. Coursework for JHU AI Finance, Lecture 8.*

[![License: MIT](https://img.shields.io/badge/License-MIT-c9a96e.svg?style=for-the-badge)](LICENSE)
[![Course: JHU AI Finance](https://img.shields.io/badge/Course-JHU%20AI%20Finance-0e3a5f.svg?style=for-the-badge)](https://ep.jhu.edu)
[![Lecture: 8](https://img.shields.io/badge/Lecture-8%20·%20Agentic%20Workflows-c9a96e.svg?style=for-the-badge)](https://github.com/jimkliew/multi-agent-finance-patterns)
[![Status: Educational](https://img.shields.io/badge/Status-Educational%20Only-c8553d.svg?style=for-the-badge)](#educational-disclaimer)

[**▶ View Live Dashboard**](https://jimkliew.github.io/multi-agent-finance-patterns/) · [Lecture Reference](https://www.anthropic.com/research/building-effective-agents) · [Report an Issue](https://github.com/jimkliew/multi-agent-finance-patterns/issues)

</div>

---

## 📋 Educational Disclaimer

> **FOR EDUCATIONAL PURPOSES ONLY.** This repository is coursework for the Johns Hopkins University AI Finance program (Lecture 8, Tier 2 Technical Assignment). It is a **hypothetical scenario created for educational purposes**. The scenarios, tickets, agents, metrics, and recommendations depicted are entirely **hypothetical and simulated**. References to "JP Morgan" or "Agentic Bank" describe a fictional money-center bank used solely as a teaching vehicle. This work is **not affiliated with, endorsed by, sponsored by, or representing JPMorgan Chase & Co.** or any of its subsidiaries. Nothing here constitutes investment advice, a banking product, or a business proposal.

---

## 🎯 What This Demonstrates

Lecture 8 of the JHU AI Finance program ("Autonomous Workflow II — Multi-Agent Swarms") presents **five orchestration patterns** for multi-agent AI systems, sourced from Anthropic's [*Building Effective Agents*](https://www.anthropic.com/research/building-effective-agents) (Dec 2024). This project applies each pattern to a realistic financial workflow:

| # | Ticket | Workflow | Pattern (Lec 8) |
|---|---|---|---|
| 1 | `JIRA-2401` | Real-time wire fraud detection | **Router** |
| 2 | `JIRA-2402` | AML / SAR auto-draft | **Orchestrator–Worker** |
| 3 | `JIRA-2403` | SMB credit underwriting memo | **Evaluator–Optimizer** |
| 4 | `JIRA-2404` | Enhanced KYC for corporate clients | **Parallel Fan-Out** |
| 5 | `JIRA-2405` | Q3 earnings → IC investment memo | **Full Multi-Agent** |

Each ticket is benchmarked against a single-agent baseline. The dashboard answers the homework's central questions:

- ✅ Why is multi-agent better than single-agent for finance work?
- ✅ What does each pattern look like in practice (diagrams, prompts, tools)?
- ✅ What broke during simulation, and what did we fix?
- ✅ Did we create a real improvement loop with an evaluator agent?
- ✅ Are we ready for enterprise production — or did we just produce "AI slop"?

---

## 🚀 Quick Start

### View the dashboard

```bash
# Just open in any modern browser
open index.html

# Or serve locally
python3 -m http.server 8000
# Then visit http://localhost:8000
```

### Run the agent simulation

```bash
python3 simulate_agents.py
# Generates 27 log events across 5 tickets in logs/
```

No dependencies. No build step. The dashboard is a single self-contained HTML file with Chart.js loaded from CDN.

---

## 📊 Key Results (Simulated)

| Metric | Value | Notes |
|---|---|---|
| Wall-clock speedup | **7.5×** | Avg across 5 tickets; best 11× |
| Analyst hours saved/day | **312** | At simulated daily volume |
| Architecture eval score | **8.4 / 10** | After improvement loop; v1 was 6.5 |
| Human-in-loop gates | **5 / 5** | Every irreversible action |
| Production-ready tickets | **3 / 5** | Honest read — two stay in pilot |

> ⚠️ **Two tickets actually cost *more* than the single-agent baseline.** That's not a bug. Evaluator–Optimizer (credit) is +62%; Parallel Fan-Out (KYC) is +10%. The lecture is explicit: cost scales with parallelism and iteration. The investment is justified only when KPI improvements warrant it. Honesty about this matters for board-level conversations.

---

## 🗂 Repository Structure

```
multi-agent-finance-patterns/
├── index.html              # The dashboard — open this in a browser
├── simulate_agents.py      # Generates Thought/Action/Observation logs
├── logs/                   # Simulated agent execution logs (JSON)
│   ├── all_events.json     # All 27 events across 5 tickets
│   ├── summary.json        # Ticket-level summary
│   └── JIRA-240{1..5}.json # Per-ticket logs
├── docs/
│   ├── cover.png           # README hero image
│   └── cover.svg           # Source file for the cover
├── LICENSE                 # MIT
└── README.md               # You are here
```

---

## 🎨 Dashboard Highlights

The dashboard reinforces every lesson from Lecture 8 across eight sections:

1. **§1 Why multi-agent** — Side-by-side comparison with animated transaction flow
2. **§2 Five tickets** — Comparative table + latency/cost charts
3. **§3 Pattern deep-dives** — Architecture diagrams, metrics, engineering trade-offs
4. **§4 Agent prompts gallery** — All 22 agent system prompts, filterable by ticket
5. **§5 Improvement loop** — Click to run evaluator → apply critiques → watch the architecture score rise from 8.4 → 9.0
6. **§6 Failure modes** — Every issue we encountered, mapped to slide 11's eight guardrails
7. **§7 Provenance logs** — Sample Thought/Action/Observation traces
8. **§8 Recommendation** — What ships, what stays in pilot, and why

---

## 🧠 Lessons Reinforced

From the lecture deck, applied here:

- **Slide 4** — Specialists beat a generalist on any workflow with sub-tasks ✓
- **Slide 5** — Workers communicate through files, not memory ✓
- **Slide 6** — Parallel wall-clock = slowest agent; cost scales linearly ✓
- **Slide 7** — Always set a hard cap on evaluator loops ✓
- **Slide 8** — Router is small and cheap; specialists are expensive ✓
- **Slide 10** — Start simple-linear; no swarms in regulated production ✓
- **Slide 11** — Every new agent is another failure mode — log, cap, gate everything ✓

---

## 🎓 Course Context

This is the Tier 2 Technical deliverable for:

- **Course:** AI Finance
- **Institution:** Johns Hopkins Whiting School of Engineering · Executive Education
- **Lecture:** 8 — *Autonomous Workflow II: From Single Agents to Multi-Agent Swarms*
- **Instructor:** Prof. Jim Liew

### Reference Material

- 📄 Anthropic — [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) (Dec 2024)
- 📄 SR 11-7 — [Federal Reserve Model Risk Management Guidance](https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm)
- 📄 NIST AI Risk Management Framework — [NIST AI RMF 1.0](https://www.nist.gov/itl/ai-risk-management-framework)

---

## 📜 License

MIT — see [LICENSE](LICENSE). This is educational content. Reuse, adapt, share — just keep the educational disclaimer intact.

---

<div align="center">

*Multi-agent systems don't fail because the agents are bad.<br/>
They fail because nobody decided who writes which file.*

**JHU AI Finance · Lecture 8 · 2026**

</div>
