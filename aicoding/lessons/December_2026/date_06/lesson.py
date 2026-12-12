from pathlib import Path

from google import genai
import requests
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from config import GOOGLE_API_KEY, MODEL
from md_file_writer import add_message_to_md_file
from utils import ask_gemini

file_name = Path(__file__).with_name("06_dec_class.md")
add_message_to_md_file(
    file_path=file_name,
    clear_file=True,
    File_title="LangChain Google GenAI Agent Response Dec 06",
)


# initialize the LLM with the Google Generative AI model and API key
llm = ChatGoogleGenerativeAI(model=MODEL, google_api_key=GOOGLE_API_KEY)

# create agent with the LLM and a tool


@tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@tool
def subtract(a: int, b: int) -> int:
    """Subtract two numbers."""
    return a - b


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


@tool
def divide(a: int, b: int) -> float:
    """Divide two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


# create an agent using create_agent function with the LLM and the tool
agent = create_agent(model=llm, tools=[add, subtract, multiply, divide])

response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "Add 10 and 5, multiply the result by 2, then subtract 4.",
            }
        ]
    }
)

add_message_to_md_file(
    file_path=file_name,
    message=response["messages"][-1].text,
    title="Agent Response",
)


# Hallucination Example Vague Question
vague_question = "What is Tesla? In one sentence, explain the company and its founder."

vague_response = ask_gemini(vague_question)
add_message_to_md_file(
    file_path=file_name, message=vague_response, title="Vague Question Response"
)
