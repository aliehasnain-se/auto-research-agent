from agents import build_search_tool, build_reader_agent, writer_chain, critic_chain

def run_research_pipeline(topic: str) -> dict:
    state = {}

    #search agent
    search_agent = build_search_tool()
    search_result = search_agent.invoke(
        {
            'messages' : [('user', f"find recent, reliable and detailed information about : {topic}")]
        }
    )
    state['search_results'] = search_result['messages'][-1].content

    #reader agent
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke(
        {
            'messages' : [('user',
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_results']}"
            )]
        }
    )
    state['scraped_content'] = reader_result['messages'][-1].content

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPPED CONTENT : \n {state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke(
        {
            'topic' : topic,
            'research' : research_combined
        }
    )

    state["feedback"] = critic_chain.invoke(
        {
            'report' : state['report']
        }
    )

    return state

# while True:
#     topic = input("Enter a research topic: ")
#     if topic.lower() == "exit":
#         break
#     result = run_research_pipeline(topic)

#     print("\n===== REPORT =====\n")
#     print(result["report"])
#     print("\n===== FEEDBACK =====\n")
#     print(result["feedback"])