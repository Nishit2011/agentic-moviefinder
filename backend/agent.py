from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent
from movie_tool import get_movie_info

# Initialize local LLM via Ollama
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

# Create the agent with our movie tool
tools = [get_movie_info]

agent = create_react_agent(
    model=llm,
    tools=tools,
    prompt="You are a helpful movie information assistant. When a user asks about a movie, use the get_movie_info tool to fetch details. Present the information in a friendly way. If the input is not a movie, politely inform the user."
)

def query_movie(user_input: str) -> str:
    """Run the agent and return the response."""
    result = agent.invoke({"messages": [("human", user_input)]})
    return result["messages"][-1].content