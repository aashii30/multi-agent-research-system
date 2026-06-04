from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv
from rich import print
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query : str) -> str: 
    """Search the web for recent and relevant information on a given topic.
    Returns titles, URLs and snippets."""
    results = tavily.search(query=query, search_depth="advanced", max_results=3)

    output = []  

    for r in results['results']:
        output.append(
            f"Title: {r['title']}\nURL: {r['url']}\nContent: {r['content'][:300]}\n"
        )
    return "\n\n".join(output)


@tool 
def scrape_url(url : str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:1500]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
    


   
