from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_plan(goal):
    prompt = f"""You are a research planner. Break the following research goal into exactly 3 specific, searchable sub-questions.

Research goal: {goal}

Return ONLY the 3 sub-questions as a numbered list, nothing else. No introduction, no explanation."""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

# Test it
if __name__ == "__main__":
    goal = "Impact of AI on the Indian job market"
    plan = get_plan(goal)
    print("RESEARCH GOAL:", goal)
    print("\nSUB-QUESTIONS:\n")
    print(plan)