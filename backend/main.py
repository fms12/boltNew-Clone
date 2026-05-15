import os
from fastapi import FastAPI
from dotenv import load_dotenv
from langchain.agents import create_agent

app = FastAPI()
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")


agent = create_agent(
    model="openai:gpt-5.4",
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What's the weather in San Francisco?"}]}
)