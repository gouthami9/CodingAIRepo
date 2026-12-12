

from pathlib import Path

from google import genai
from google.genai import types
from config import GOOGLE_API_KEY, MODEL
from logging_utils import LOG_FILE, log_message
from md_file_writer import add_message_to_md_file


client = genai.Client(api_key=GOOGLE_API_KEY)

file_name = Path(__file__).with_name("first_class.md")
add_message_to_md_file(
    file_path=file_name,
    File_title="First Lesson",
    clear_file=True,
)

# response = client.models.generate_content(
#     model="gemini-3.5-flash", contents="Hello there"
# )
# print(response.text)


# @title SAMPLE chat bot
CHAT_BOT_INSTRUCTIONS = "You are a helpful assistant. Who is friendly and explain the complex details of Rubik's Cube in simple terms limiting them to 50 words."

config = types.GenerateContentConfig(systemInstruction=CHAT_BOT_INSTRUCTIONS)

sample_chatbot = client.chats.create(model=MODEL, config=config)

sample_questions = [
    "What is a Rubik's Cube?",
    "Can you explain the history of Rubik's Cube?",
    "what are the different types of Rubik's Cubes available in the market?",
    " what are total number of rubik's cubes available in the market?",
]

add_message_to_md_file(
    file_path=file_name,
    title='Conversation Example'
)

for question in sample_questions:
    response = sample_chatbot.send_message(question)
    log_message(question, response)
    add_message_to_md_file(
        file_path=file_name,
        subtitle=question,
        message=response.text,
    )