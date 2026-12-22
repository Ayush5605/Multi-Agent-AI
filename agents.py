from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search,scrape_tool
import os
from dotenv import load_dotenv
load_dotenv()


#model setup
llm=ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

#1st agent
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search]
    )

#2nd agent
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_tool]
    )

#writer chain using lcel

writer_prompt=ChatPromptTemplate.from_messages(
    [
        ("System","You are an expert research writer,write clear,structured and insightful report"),
        ("human","""Write a detailed report on the topic below.
        
        Topic:{topic}
        Research Gathered:
        {research}
        
        Structure the report as:
        -Introduction
        -Key findings (minimum 3 well-explained points)
        -Conclusion
        -Sources(list all URLs found in research)
        
        Be detailed,factual and professional."""),

    ]
)


writer_chain=writer_prompt | llm | StrOutputParser()



