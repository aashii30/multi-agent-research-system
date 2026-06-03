import re
from tools import scrape_url
from agents import build_reader_agent , build_search_agent , writer_chain , critic_chain

def run_research_pipeline(topic : str) -> dict:

    state = {}

    #Step 1 - Search agent working 
    print("\n"+" ="*50)
    print("Step 1 - Search agent is working...")
    print("="*50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
    "messages": [
        ("user", f"""Use the web_search tool to find recent and reliable information about: {topic}
         Important:
         - You must call the web_search tool.
         - Do not remove URLs.
         - Return results only in this format:
         Title: ...
         URL: ...
         Content: ...
         Give at least 3 results.""") ]})
    state["search_results"] = search_result["messages"][-1].content

    print("\n search result ",state['search_results'])

    # Step 2 - Direct Scraping Tool
    print("\n" + " =" * 50)
    print("Step 2 - Scraping top resource directly...")
    print("=" * 50)
    urls = re.findall(r"https?://[^\s]+", state["search_results"])
    if not urls:
        raise ValueError("No URLs found in search results.")
    selected_url = urls[0]
    state["scraped_content"] = scrape_url.invoke(selected_url)
    print("\nscraped content: \n", state["scraped_content"])

    
    #Step 3 - Writer chain 

    print("\n"+" ="*50)
    print("Step 3 - Writer is drafting the report ...")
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

    #Step 4 - Critic report 
    print("\n"+" ="*50)
    print("Step 4 - Critic is reviewing the report ")
    print("="*50)

    state["feedback"] = critic_chain.invoke({
        "report":state['report']
    })

    print("\n critic report \n", state['feedback'])

    return state 



if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")
    run_research_pipeline(topic)