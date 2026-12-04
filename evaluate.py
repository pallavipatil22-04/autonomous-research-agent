import time
import re
import csv
import requests

from planner import get_plan
from researcher import research_subquestion
from critic import critique_research
from writer import write_report

TOPICS = [
    "Current state of UPI adoption and digital payments growth in India",
    "Impact of remote work on productivity",
    "Impact of AI on the Indian job market",
    "Should India regulate AI development through dedicated legislation?",
    "Recent advances in retrieval-augmented generation for enterprise applications",
    "Growth of electric vehicle adoption in India",
    "Impact of social media on teenage mental health",
    "Current state of renewable energy in India",
]

MAX_LOOPS = 3


def run_once(goal):
    """Runs the full agent once and returns the report plus measurements."""
    start = time.time()

    plan = get_plan(goal)
    subquestions = [line.split(". ", 1)[1] for line in plan.strip().split("\n") if ". " in line]

    all_findings = ""
    for i, sq in enumerate(subquestions, 1):
        all_findings += f"\n{i}. {research_subquestion(sq)}\n"

    loops = 0
    approved = False
    while loops < MAX_LOOPS:
        loops += 1
        critique = critique_research(goal, all_findings)
        if "DECISION: YES" in critique.upper():
            approved = True
            break
        missing = [l for l in critique.split("\n") if l.startswith("MISSING:")]
        if missing and missing[0].strip() != "MISSING: none":
            new_q = missing[0].replace("MISSING:", "").strip()
            all_findings += f"\n{len(subquestions) + 1}. {research_subquestion(new_q)}\n"

    report = write_report(goal, all_findings)
    latency = time.time() - start
    return report, loops, approved, latency


def check_citations(report):
    """Finds every URL in the report and checks whether it opens."""
    urls = re.findall(r'https?://[^\s\)\]>"]+', report)
    urls = list(dict.fromkeys(u.rstrip(".,*") for u in urls))
    valid = 0
    for url in urls:
        try:
            r = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"}, stream=True)
            if r.status_code < 400:
                valid += 1
        except Exception:
            pass
    return valid, len(urls)


if __name__ == "__main__":
    rows = []

    for n, goal in enumerate(TOPICS, 1):
        print(f"\n[{n}/{len(TOPICS)}] {goal}")
        try:
            report, loops, approved, latency = run_once(goal)
            valid, total = check_citations(report)
            rows.append({
                "topic": goal,
                "latency_sec": round(latency, 1),
                "loops": loops,
                "critic_approved": approved,
                "valid_citations": valid,
                "total_citations": total,
            })
            print(f"   done in {latency:.1f}s | loops: {loops} | approved: {approved} | citations: {valid}/{total}")
        except Exception as e:
            print(f"   FAILED: {e}")
        time.sleep(5)

    if rows:
        with open("eval_results.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)

        n = len(rows)
        avg_latency = sum(r["latency_sec"] for r in rows) / n
        avg_loops = sum(r["loops"] for r in rows) / n
        total_valid = sum(r["valid_citations"] for r in rows)
        total_cites = sum(r["total_citations"] for r in rows)
        approved_count = sum(1 for r in rows if r["critic_approved"])

        print("\n" + "=" * 50)
        print("SUMMARY")
        print("=" * 50)
        print(f"Topics completed:        {n}/{len(TOPICS)}")
        print(f"Average latency:         {avg_latency:.1f} s")
        print(f"Average loops:           {avg_loops:.1f}")
        print(f"Critic approved:         {approved_count}/{n}")
        if total_cites:
            print(f"Citation validity:       {total_valid}/{total_cites} ({100 * total_valid / total_cites:.0f}%)")
        print("Cost per report:         $0 (Groq + Tavily free tiers)")
        print("\nFull results saved to eval_results.csv")