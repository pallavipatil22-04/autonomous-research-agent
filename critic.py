from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
def critique_research(goal, all_findings):
    prompt = f"""You are a research critic. Review the findings below against the original research goal.

Original goal: {goal}

Findings so far:
{all_findings}

Your job is ONLY to check coverage, not depth or perfection. Answer YES if the findings touch on at least 3 distinct relevant aspects of the goal, even if some details could theoretically be expanded further. Only answer NO if there is a clear, major gap — an entire important angle that is completely missing, not just "could be more detailed."

Reply in EXACTLY this format:
DECISION: YES or NO
REASON: one sentence explaining why
MISSING: if NO, what specific sub-question should be researched next. If YES, write "none"."""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content