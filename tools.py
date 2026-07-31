import os 
import requests
from langchain.tools import tool

from bs4 import BeautifulSoup
from tavily import TavilyClient
from dotenv import load_dotenv
from rich import print

load_dotenv()


tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
@tool
def web_search(query:str)->str:
    """ 
    Search the web for recent and reliable information on a topic.
    Returns Titles, URL and content.
    """
    results = tavily.search(query=query,max_results=5)
    
    out = []
    for r in results['results']:
        out.append(
            f"Title: {r['title']}\n"
            f"URL: {r['url']}\n"
            f"Snippet: {r['content'][:300]}\n"
        )
    return "\n-----------------------------------------------------------------------\n".join(out)

# print(web_search.invoke("what are Latest news on Indian Rupees as compared to Us  Dollar ? "))

print("\n--------------------------------------\n")

@tool 
def scrape_url(url:str)->str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    
    try:
        # This sends an HTTP request.-Equivalent:-Open browser → visit website.
        resp =requests.get(
            url,
            timeout=8,
            headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}
            )
        soup = BeautifulSoup(resp.text,"html.parser")
        for tag in soup(["nav","footer","style","script"]):
            tag.decompose()
        return soup.get_text(separator=" ",strip=True)[:3000]
    
    except Exception as e:
        return f"could not scrape URL : {str(e)}"

myUrl = "https://timesofindia.indiatimes.com/entertainment/english/hollywood/news/hollywoods-biggest-sequels-still-to-come-in-2026-from-toy-story-5-to-avengers-doomsday/photostory/131290281.cms"
result = scrape_url.invoke(myUrl)
# print(result)