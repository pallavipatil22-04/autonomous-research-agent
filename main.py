from planner import get_plan
from researcher import research_subquestion
from critic import critique_research
from writer import write_report

def run_agent(goal, max_loops=3):
    print(f"\n GOAL: {goal}\n")

    # Step 1: Plan
    print(" Planning...")
    plan = get_plan(goal)
    subquestions = [line.split(". ", 1)[1] for line in plan.strip().split("\n") if ". " in line]
    print(f"Generated {len(subquestions)} sub-questions.\n")

    # Step 2: Research each sub-question
    all_findings = ""
    for i, sq in enumerate(subquestions, 1):
        print(f" Researching ({i}/{len(subquestions)}): {sq}")
        findings = research_subquestion(sq)
        all_findings += f"\n{i}. {findings}\n"

    # Step 3: Critic loop (self-correction)
    loop_count = 0
    while loop_count < max_loops:
        print(f"\n Critiquing research (loop {loop_count + 1})...")
        critique = critique_research(goal, all_findings)
        print(critique)

        if "DECISION: YES" in critique.upper():
            print("\n Research approved by critic.")
            break

        # Extract the missing sub-question and research it
        missing_line = [l for l in critique.split("\n") if l.startswith("MISSING:")]
        if missing_line and missing_line[0].strip() != "MISSING: none":
            new_subq = missing_line[0].replace("MISSING:", "").strip()
            print(f"\n Filling gap: {new_subq}")
            extra_findings = research_subquestion(new_subq)
            all_findings += f"\n{len(subquestions)+1}. {extra_findings}\n"

        loop_count += 1

    # Step 4: Write final report
    print("\n Writing final report...\n")
    report = write_report(goal, all_findings)

    return report

if __name__ == "__main__":
    goal = input("Enter your research goal: ")
    final_report = run_agent(goal)

    print("\n" + "="*50)
    print("FINAL REPORT")
    print("="*50 + "\n")
    print(final_report)

    # Save to file
    with open("report.md", "w", encoding="utf-8") as f:
        f.write(final_report)
    print("\n Report saved to report.md")