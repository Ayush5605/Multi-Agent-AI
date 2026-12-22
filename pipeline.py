from agents import build_reader_agent,build_search_agent,writer_chain,critic_chain


def run_research_pipeline(topic:str)->dict:

    state={}

    #search_agent
    print("\n"+"="*50)
    print("Step1:- search agent is working...")
    print("="*50)


    search_agent=build_search_agent()
    search_result=search_agent.invoke({
        "messages":[
            ("user",f"Find recent,reliale and detailed information anout:{topic}")
        ]
    })
    state["search_results"]=search_result['messages'][:-1].content

    print("\n search result",state["search_results"])


    #step2:- reader_agent
    print("\n"+"="*50)
    print("Step1:- reader agent is scraping...")
    print("="*50)

    reader_agent=build_reader_agent()
    reader_result=reader_agent.invoke(
        {
            "messages":[("user",
                        f"Based on following search results about{topic}",
                        f"pick the most relevant URL and scrape it for deeper content.\n\n"
                        f"Search Results:\n{state['search_results'][:800]}"
                        )]


})

    state['scraped_content']=reader_result['messages'][-1].content
    print("\n scraped result",state["scraped_content"])
