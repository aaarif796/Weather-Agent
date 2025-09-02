from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from .tools import fetch_weather, fetch_forecast, remember_city, recall_city
from utils.config import HF_API_KEY
from langchain.memory import ConversationBufferMemory

# Hugging Face LLM
llm = ChatOpenAI(
    temperature=0.0,
    model="openai/gpt-oss-20b",
    base_url="https://router.huggingface.co/v1",
    api_key=HF_API_KEY,
)

# Tools
tools = [fetch_weather, fetch_forecast, remember_city, recall_city]


# Custom system prompt
prompt_message = (
    "You are a weather assistant. "
    "If the user does not mention the city, infer it from prior conversation. "
    "If they mention a place/landmark, identify the parent city and fetch its weather. "
    "Use fetch_forecast if the user asks for future weather. "
    "Respond in **Markdown format**."
)

# Create agent
weather_agent = create_react_agent(
    model=llm,
    tools=tools,
    prompt=prompt_message,
)
