# Install the integration with: pip install langchain-google-genai
from functools import partial
from pathlib import Path

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from config import GOOGLE_API_KEY, MODEL
from md_file_writer import add_message_to_markdown_file

CHAT_BOT_OUTPUT_FILE = Path(__file__).with_name("chat_bot_output_class.md")
write_output = partial(
    add_message_to_markdown_file, file_path=CHAT_BOT_OUTPUT_FILE
)

langchain_chat_bot = ChatGoogleGenerativeAI(
    model=MODEL, google_api_key=GOOGLE_API_KEY
)


write_output(
    clear_file=True,
    file_title="LangChain Google GenAI Chat Bot",
)

# direct usage
direct_response = langchain_chat_bot.invoke("What is a Rubik's Cube?")
write_output(
    message=direct_response.text,
    title="Direct Response",
)


# Usage with LangChain messages
messages = [
    SystemMessage(
        content="You are a helpful assistant. Who is friendly and explain the complex details of Rubik's Cube in simple terms limiting them to 50 words."
    ),
    HumanMessage(content="What is a Rubik's Cube?"),
]

using_messages_list = langchain_chat_bot.invoke(messages)


write_output(
    message=using_messages_list.text,
    title="Response with Messages",
)


# Usage with LangChain prompts

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful assistant. Who is friendly and explain the complex details of Rubik's Cube in simple terms limiting them to 50 words.",
        ),
        ("human", "What is a Rubik's Cube?"),
    ]
)

formatted_prompt = prompt.format_messages()

using_prompt = langchain_chat_bot.invoke(formatted_prompt)
write_output(
    message=using_prompt.text,
    title="Response with Prompt",
)

# Usage with LangChain prompts and variables

prompt_with_variables = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful assistant. Who is friendly and explain the complex details of Rubik's Cube in simple terms limiting them to {length} words. where the you are explaining it to {age} old.",
        ),
        ("human", "{question}"),
    ]
)

prompt_variables = {"length": 50, "age": 10, "question": "What is a Rubik's Cube?"}
variables_formatted_prompt = prompt_with_variables.format_prompt(**prompt_variables)
write_output(
    title="Prompt with Variables",
    message=f"Variables: {prompt_variables}",
)
for msg in variables_formatted_prompt.to_messages():
    write_output(
        message=f"Message Type - {msg.type}: {msg.content}",
    )

prompt_with_variables_response = langchain_chat_bot.invoke(variables_formatted_prompt)
write_output(
    message=prompt_with_variables_response.text,
    subtitle="Output",
)


# Usage with LangChain prompts and variables and output parser
text = "My name is [NAME], I am [AGE] years old and my email address is [EMAIL]."

response = langchain_chat_bot.invoke(
    "Give me the name, the age and the email address"
    + text
    + "Give me a JSON with Keys Name, Age, Email"
)

write_output(
    message=response.text,
    title="Response with Output Parser",
)
