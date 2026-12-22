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