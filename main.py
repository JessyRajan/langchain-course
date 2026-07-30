
from dotenv import load_dotenv
load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
#from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
@tool
def search(query: str) -> str:
    """
    Search the web for the query
    Args:
        query: The query to search for
    Returns:
        The search results
    """

    print(f"Searching for {query}")
    return "This is a test response"

#create the agent
#llm = ChatOpenAI("gpt-5")
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)
tools = [search]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello, World!")
    result = agent.invoke({"messages": [HumanMessage(content="What is the weather in Tokyo?")]})
    print(result)
    #print(result["messages"][-1].content)


if __name__ == "__main__":
    main()