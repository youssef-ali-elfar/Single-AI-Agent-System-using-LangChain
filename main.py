import os
import certifi
import requests
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.tools import tool
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub

# ==========================================
# LOAD ENV VARIABLES
# ==========================================
os.environ["SSL_CERT_FILE"] = certifi.where()
load_dotenv()

OPEN_ROUTER_KEY = os.getenv("OPEN_ROUTER_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
WEATHERSTACK_API_KEY = os.getenv("WEATHERSTACK_API_KEY")

if not OPEN_ROUTER_KEY:
    raise ValueError("OPEN_ROUTER_KEY is missing. Add it to your .env file.")

# ==========================================
# SEARCH TOOL
# ==========================================
search_tool = TavilySearchResults(max_results=2)

# ==========================================
# WEATHER TOOL
# ==========================================
@tool
def get_weather_data(city: str) -> str:
    """
    Fetch current weather information for a city.
    """
    url = (
        f"https://api.weatherstack.com/current?"
        f"access_key={WEATHERSTACK_API_KEY}&query={city}"
    )
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
    except requests.RequestException as e:
        return f"Weather request failed for {city}: {e}"

    if "current" not in data:
        return f"Could not fetch weather data for {city}"

    return (
        f"City: {city}\n"
        f"Temperature: {data['current']['temperature']}°C\n"
        f"Weather: {data['current']['weather_descriptions'][0]}\n"
        f"Humidity: {data['current']['humidity']}%"
    )

tools = [search_tool, get_weather_data]

# ==========================================
# LLM (via OpenRouter)
# ==========================================
def build_llm():
    return ChatOpenAI(
        model="openai/gpt-3.5-turbo",   # OpenRouter model naming: "<provider>/<model>"
        temperature=0,
        api_key=OPEN_ROUTER_KEY,
        base_url="https://openrouter.ai/api/v1",
    )

# ==========================================
# AGENT / EXECUTOR
# ==========================================
def build_agent_executor():
    llm = build_llm()
    prompt = hub.pull("hwchase17/react")
    agent = create_react_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )
    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True
    )

def run_query(query: str) -> str:
    executor = build_agent_executor()
    response = executor.invoke({"input": query})
    return response["output"]

def stream_query(query: str):
    """
    Generator that yields text chunks as the agent works:
    - tool calls (actions)
    - tool results (observations)
    - the final answer
    Useful for st.write_stream() or live CLI printing.
    """
    executor = build_agent_executor()
    for chunk in executor.stream({"input": query}):
        # Agent decided to call a tool
        if "actions" in chunk:
            for action in chunk["actions"]:
                yield f"\n🔧 Using tool `{action.tool}` with input: {action.tool_input}\n"
        # Result came back from a tool
        if "steps" in chunk:
            for step in chunk["steps"]:
                yield f"📄 Observation: {step.observation}\n"
        # Final answer
        if "output" in chunk:
            yield f"\n✅ {chunk['output']}"

# ==========================================
# CLI ENTRY POINT
# ==========================================
if __name__ == "__main__":
    query = "Find the capital of India and then find its current weather."
    print("\n========================")
    print("STREAMING OUTPUT")
    print("========================\n")
    for chunk in stream_query(query):
        print(chunk, end="", flush=True)
    print()