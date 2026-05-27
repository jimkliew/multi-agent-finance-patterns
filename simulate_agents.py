"""
JPM Agentic Bank — Multi-Agent Simulation
Lecture 8 Homework — Tier 2 Technical

Simulates 5 Jira tickets, each mapped to one of the 5 patterns from the lecture.
Logs every Thought / Action / Observation per agent (slide 11: 'Lost provenance' guardrail).
Produces JSON log files for the dashboard and a summary.
"""
import json, random, time
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)  # reproducible
OUT = Path(__file__).parent / "logs"
OUT.mkdir(exist_ok=True)

# ---------- Ticket → Pattern map (each ticket teaches one pattern from Lec 8) ----------
TICKETS = [
    {
        "id": "JIRA-2401", "title": "Real-time wire fraud detection on >$1M transfers",
        "pattern": "Router & Handoff",
        "agents": ["Router", "FraudSpecialist", "AMLSpecialist", "SanctionsSpecialist"],
        "volume": 8400,  # tx/day
        "single_agent_ms": 4200, "multi_agent_ms": 380,
        "single_agent_cost": 0.42, "multi_agent_cost": 0.08,
        "iterations": 1,
        "human_in_loop": "SAR filing & account freeze require human approval",
        "kpi": "False-positive rate", "single_kpi": 0.187, "multi_kpi": 0.041,
    },
    {
        "id": "JIRA-2402", "title": "AML/SAR auto-draft for suspicious transaction patterns",
        "pattern": "Orchestrator–Worker",
        "agents": ["Orchestrator", "PatternDetector", "EvidenceGatherer", "SARDrafter"],
        "volume": 240,  # cases/day
        "single_agent_ms": 188000, "multi_agent_ms": 41000,
        "single_agent_cost": 4.80, "multi_agent_cost": 1.95,
        "iterations": 1,
        "human_in_loop": "BSA officer reviews & signs every SAR before FinCEN submission",
        "kpi": "Analyst review time (min)", "single_kpi": 47.0, "multi_kpi": 11.5,
    },
    {
        "id": "JIRA-2403", "title": "SMB credit underwriting memo (loans <$500K)",
        "pattern": "Evaluator–Optimizer",
        "agents": ["Generator", "Evaluator", "Generator", "Evaluator", "Generator"],
        "volume": 95,  # apps/day
        "single_agent_ms": 92000, "multi_agent_ms": 64000,
        "single_agent_cost": 2.10, "multi_agent_cost": 3.40,  # MORE expensive — honest!
        "iterations": 4,  # loops until quality bar
        "human_in_loop": "Credit officer signs every decision; AI never auto-approves",
        "kpi": "Credit-memo quality (1–10)", "single_kpi": 6.4, "multi_kpi": 8.9,
    },
    {
        "id": "JIRA-2404", "title": "Enhanced KYC for new corporate clients",
        "pattern": "Parallel Fan-Out",
        "agents": ["SanctionsCheck", "AdverseMediaCheck", "UBOCheck", "PEPCheck",
                   "LitigationCheck", "Aggregator"],
        "volume": 60,  # new clients/day
        "single_agent_ms": 312000, "multi_agent_ms": 58000,
        "single_agent_cost": 6.20, "multi_agent_cost": 6.80,  # parallel costs linear+overhead
        "iterations": 1,
        "human_in_loop": "Compliance approves onboarding; AI surfaces, humans decide",
        "kpi": "Coverage of risk sources", "single_kpi": 0.62, "multi_kpi": 0.97,
    },
    {
        "id": "JIRA-2405", "title": "Q3 earnings call → IC investment memo",
        "pattern": "Full Multi-Agent (Orchestrator + Specialists + Evaluator)",
        "agents": ["Orchestrator", "Scout", "Analyst", "Risk", "Writer", "Evaluator"],
        "volume": 12,  # memos/day during earnings
        "single_agent_ms": 2700000,  # ~45 min, matches slide 15
        "multi_agent_ms": 360000,    # ~6 min, matches slide 15
        "single_agent_cost": 8.40, "multi_agent_cost": 3.20,
        "iterations": 2,
        "human_in_loop": "PM reviews before publication to research portal",
        "kpi": "Memo quality (Sr. analyst grade)", "single_kpi": 7.1, "multi_kpi": 9.2,
    },
]

# ---------- Log emission ----------
def log_event(ticket_id, agent, thought, action, observation, t_offset_ms):
    return {
        "ts": (datetime(2026,5,26,9,15,0) + timedelta(milliseconds=t_offset_ms)).isoformat(),
        "ticket": ticket_id, "agent": agent,
        "thought": thought, "action": action, "observation": observation,
    }

def simulate_ticket(t):
    events = []
    t_ms = 0
    n_agents = len(t["agents"])
    for i, agent in enumerate(t["agents"]):
        step_time = t["multi_agent_ms"] // max(n_agents, 1)
        events.append(log_event(t["id"], agent,
            thought=f"Need to handle {t['pattern']} step {i+1}",
            action=f"{agent}.execute()",
            observation=f"completed in {step_time}ms; emitted output to shared state",
            t_offset_ms=t_ms))
        t_ms += step_time
    # evaluator loop entries for ticket 3 and 5
    if t["iterations"] > 1:
        scores = []
        base = t["multi_kpi"] - 1.5
        for k in range(t["iterations"]):
            s = round(base + 0.4*k + random.uniform(-0.1, 0.15), 2)
            scores.append(s)
        events.append(log_event(t["id"], "Evaluator",
            thought=f"Scoring across {t['iterations']} iterations",
            action="rubric.apply()",
            observation=f"scores={scores} → converged at {t['multi_kpi']}",
            t_offset_ms=t_ms))
    return events

def main():
    all_events = []
    summary = []
    for t in TICKETS:
        events = simulate_ticket(t)
        all_events.extend(events)
        # write per-ticket log
        (OUT / f"{t['id']}.json").write_text(json.dumps(events, indent=2))
        summary.append({
            "id": t["id"], "pattern": t["pattern"], "title": t["title"],
            "agents": t["agents"], "volume_per_day": t["volume"],
            "single_ms": t["single_agent_ms"], "multi_ms": t["multi_agent_ms"],
            "speedup_x": round(t["single_agent_ms"] / t["multi_agent_ms"], 1),
            "single_cost_usd": t["single_agent_cost"],
            "multi_cost_usd": t["multi_agent_cost"],
            "iterations": t["iterations"],
            "human_gate": t["human_in_loop"],
            "kpi_name": t["kpi"], "single_kpi": t["single_kpi"], "multi_kpi": t["multi_kpi"],
        })
    (OUT / "all_events.json").write_text(json.dumps(all_events, indent=2))
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2))
    print(f"Wrote {len(all_events)} log events for {len(TICKETS)} tickets to {OUT}")

if __name__ == "__main__":
    main()
