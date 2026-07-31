# for spearte showning of crtique and report generetd 

from agents import critic_chain, writer_chain, build_search_agent, build_reader_agent

def generate_draft(topic: str) -> dict:
    """Executes the search, scrape, and initial report writing."""
    state = {}
    
    # 1. Search
    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
    })
    state["search_result"] = search_result['messages'][-1].content
    
    # 2. Scrape
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [
            (
                "user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_result'][:800]}" 
            )
        ]
    })
    state["scraped_content"] = reader_result["messages"][-1].content

    # 3. Write Report
    research_combined = (
        f"SEARCH RESULTS:\n{state['search_result']}\n\n"
        f"SCRAPED CONTENT:\n{state['scraped_content']}"
    )
    
    report = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })
    state["report"] = report
    
    return state

def generate_critique(report: str) -> str:
    """Takes an existing report and runs the critic chain on it."""
    critique = critic_chain.invoke({
        "report": report
    })
    return critique