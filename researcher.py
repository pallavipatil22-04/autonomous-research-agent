from dotenv import load_dotenv
import os
from groq import Groq
from tavily import TavilyClient

load_dotenv()
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def research_subquestion(subquestion):
    # Step 1: Search the web (real tool call)
    search_results = tavily_client.search(query=subquestion, max_results=3)

    # Step 2: Combine search snippets into one block of text
    combined_text = ""
    for result in search_results["results"]:
        combined_text += f"Source: {result['url']}\n{result['content']}\n\n"

    # Step 3: Ask the LLM to extract key facts from real search data
    prompt = f"""Based on the following search results, extract the key facts relevant to this question: {subquestion}

Search results:
{combined_text}

Give a concise summary of findings (3-5 sentences), and mention which source(s) the facts came from."""

    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

# Test it
if __name__ == "__main__":
    subquestion = "How does AI affect employment opportunities and job displacement in India?"
    findings = research_subquestion(subquestion)
    print("SUB-QUESTION:", subquestion)
    print("\nFINDINGS:\n")
    print(findings)