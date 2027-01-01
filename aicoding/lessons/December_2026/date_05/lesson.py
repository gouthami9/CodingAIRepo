from functools import partial
from pathlib import Path

from google import genai
from langchain.agents import create_agent
from openai import OpenAI
import requests
from config import *
from md_file_writer import add_message_to_markdown_file
from google.genai import types

file_name = Path(__file__).with_name("05_dec_class.md")
write_output = partial(add_message_to_markdown_file, file_path=file_name)

write_output(clear_file=True, file_title="Google GenAI Client Test")

# sample code to test the google genai client
client = genai.Client(api_key=API_KEY.GOOGLE.value)

response = client.models.generate_content(
    model=MODEL,
    contents="Who is the director of RRR movie?, Give me all movies directed by him.",
)
write_output(message=response.text, subtitle="Response from Google GenAI Client")

# OpenAI client test
openai_client = OpenAI(
    api_key=API_KEY.GOOGLE.value,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)


messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "Who is the director of RRR movie?, Give me all movies directed by him."},
]

response = openai_client.chat.completions.create(
    model=MODEL,
    messages=messages,
)   
write_output(
    message=response.choices[0].message.content,
    subtitle="Response from OpenAI Client",
)


# Waether API test
def get_current_temperature(location: str) -> dict:
    """Fetch current weather details for a city."""
    url = OPEN_WEATHER_API_URL

    params = {
        "q": location,
        "appid": API_KEY.OPEN_WEATHER.value,
        "units": "metric",
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()

    return {
        "location": data["name"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"],
    }


weather_tools = [get_current_temperature]

weather_question = "What is the current temperature in San Francisco?"
conversation = [
    types.Content(role="user", parts=[types.Part(text=weather_question)])
]


def ask_gemini_model(model, contents, tools=None):
    config = (
        types.GenerateContentConfig(
            tools=tools,
            automatic_function_calling=types.AutomaticFunctionCallingConfig(
                disable=False
            ),
        )
        if tools
        else None
    )
    return client.models.generate_content(
        model=model,
        contents=contents,
        config=config,
    )

weather_response = ask_gemini_model(
    model=MODEL,
    contents=conversation,
    tools=weather_tools,
)
write_output(
    message=weather_response.text,
    subtitle="Google GenAI weather tool response",
)


# weather using LangChain
import time, requests
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool

llm = ChatGoogleGenerativeAI(
    model=MODEL,google_api_key=API_KEY.GOOGLE.value)

@tool
def get_current_temperature(location: str) -> dict:
    """Get the current weather details for a city."""
    url = OPEN_WEATHER_API_URL

    params = {
        "q": location,
        "appid": API_KEY.OPEN_WEATHER.value,
        "units": "metric",
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()

    return {
        "location": data["name"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"],
    }

agent = create_agent(model=llm, tools=[get_current_temperature])
response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What is the current temperature in San Francisco?",
            }
        ]
    }
)
write_output(
    message=response["messages"][-1].text,
    title="LangChain Weather Agent Response",
)
