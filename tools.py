import requests
import os
from langchain.tools import tool
from bs4 import BeautifulSoup
from tavily import TavilyClient
from dotenv import load_dotenv
from rich import print
load_dotenv()

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query : str) -> str:
    """Search the web for recent and reliable information on a topic. Return Title, Url, Snippets."""
    response = tavily_client.search(
        query=query,
        max_results=5
    )

    if not response.get("results"):
        return "no result found"

    results = []
    for r in response['results']:
        results.append(
            f"Title: {r.get('title', 'N/A')}\n"
            f"Content: {r.get('content', 'N/A')}\n"
            f"URL: {r.get('url', 'N/A')}"
        )  

    return "\n\n".join(results)

@tool
def scrape_url(url : str) -> str:
    """Scrapes and returns clean text content for a given url for deeping reading."""
    try:
        response = requests.get(
            url=url, 
            timeout=8, 
            headers={"User-Agent": "Mozilla/5.0"}
        )
        soup = BeautifulSoup(response.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
                tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:3000]
    except Exception as e:
         return f"Error scraping {url}: {str(e)}"

    