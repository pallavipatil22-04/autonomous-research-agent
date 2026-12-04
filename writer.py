from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def write_report(goal, all_findings):
    prompt = f"""You are a research report writer. Write a clear, well-structured report based on the findings below.

Research goal: {goal}

Findings:
{all_findings}

Format the report in Markdown with:
- A title
- A brief introduction (2-3 sentences)
- Key sections with headings based on themes in the findings
- A short conclusion
- A "A "Sources" section listing ONLY full URLs (starting with http:// or https://) that appear in the findings. Do not include source names without a URL (e.g., skip mentions like "Reddit" or "a Facebook post" if no actual link is given)."""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

# Test it
if __name__ == "__main__":
    goal = "Impact of AI on the Indian job market"
    findings = """1. NASSCOM-FICCI-EY study (2017): AI will create new jobs - 9% of workforce in new roles, 37% in radically changed roles. Source: ris.org.in
2. AI causes job displacement in repetitive, predictable work. Source: rsisinternational.org
3. Broadband India Forum: AI/IoT could create 2.8 million jobs in rural India over 8-10 years.
4. LinkedIn report: 94% of Indian professionals use AI in job search."""

    report = write_report(goal, findings)
    print(report)