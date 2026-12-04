from dotenv import load_dotenv
import os
from tavily import TavilyClient

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

response = client.search(query="latest AI news India")

for result in response["results"][:3]:
    print(result["title"])
    print(result["url"])
    print("---")