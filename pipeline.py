
from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain


def run_research_pipeline(topic: str) -> dict:

    state = {}

    # Step 1: Search Agent
    print("\n" + "=" * 50)
    print("Step1:- search agent is working...")
    print("=" * 50)

    search_agent = build_search_agent()

    search_result = search_agent.invoke({
        "messages": [
            ("user", f"Find recent, reliable and detailed information about: {topic}")
        ]
    })

    state["search_results"] = search_result["messages"][-1].content

    print("\nSearch result:", state["search_results"])


    # Step 2: Reader Agent
    print("\n" + "=" * 50)
    print("Step2:- reader agent is scraping...")
    print("=" * 50)

    reader_agent = build_reader_agent()

    reader_result = reader_agent.invoke({
        "messages": [
            (
                "user",
                f"Based on the following search results about {topic}, "
                f"pick the most relevant URLs and scrape them for deeper content.\n\n"
                f"Search Results:\n{state['search_results'][:800]}"
            )
        ]
    })

    state["scraped_content"] = reader_result["messages"][-1].content

    print("\nScraped result:", state["scraped_content"])


    # Step 3: Writer Chain
    print("\n" + "=" * 50)
    print("Step3:- writer chain assembled!...")
    print("=" * 50)

    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\nFinal research report:\n", state["report"])


    # Step 4: Critic Chain
    print("\n" + "=" * 50)
    print("Step4:- critic chain assembled!...")
    print("=" * 50)

    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })

    print("\nCritic report:\n", state["feedback"])

    return state


if __name__ == "__main__":
    topic = input("\nEnter research topic: ")
    run_research_pipeline(topic)
