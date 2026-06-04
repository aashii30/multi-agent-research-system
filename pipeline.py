from agents import build_reader_agent , build_search_agent , writer_chain , critic_chain
from tools import web_search, scrape_url
import re
from agents import writer_chain, critic_chain

def run_research_pipeline(topic : str) -> dict:

    state = {}

    #search agent working 
    print("\n"+" ="*50)
    print("step 1 - search agent is working ...")
    print("="*50)

    search_result = web_search.invoke(
    f"Find recent, reliable and detailed information about: {topic}")
    state["search_results"] = search_result
    print("\nSEARCH RESULTS:\n")
    print(state["search_results"])

    

    #step 2 - reader agent 
    print("\n"+" ="*50)
    print("step 2 - Reader agent is scraping top resources ...")
    print("="*50)
    
    urls = re.findall(
    r'URL:\s*(https?://[^\s]+)',
    state["search_results"])

    if not urls:
        print("No URLs found.")
        return state
    all_scraped_content = ""
    
    for i, url in enumerate(urls[:3], start=1):
        print(f"\nScraping URL {i}: {url}")

        scraped_content = scrape_url.invoke(url)
        
        all_scraped_content += (
        f"\n\n===== SOURCE {i} =====\n"
        f"URL: {url}\n\n"
        f"{scraped_content}\n")
        
    state["scraped_content"] = all_scraped_content
    
    
    print("\nSCRAPED CONTENT:\n")
    print(state["scraped_content"])

    #step 3 - writer chain 

    print("\n"+" ="*50)
    print("step 3 - Writer is drafting the report ...")
    print("="*50)

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic" : topic,
        "research" : research_combined
    })

    print("\n Final Report\n",state['report'])

    #critic report 

    print("\n"+" ="*50)
    print("step 4 - critic is reviewing the report ")
    print("="*50)

    state["feedback"] = critic_chain.invoke({
        "report":state['report']
    })

    print("\n critic report \n", state['feedback'])

    return state



if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")
    run_research_pipeline(topic) 