from pathlib import Path

from config import GOOGLE_API_KEY, MODEL
from md_file_writer import add_message_to_md_file

from langchain_core.messages import SystemMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

output_file = Path(__file__).with_name("12_dec_class.md")
# Sample Project to find the fraud messages
add_message_to_md_file(
    file_path=output_file,
    File_title="Fraudulent Message Detection",
    clear_file=True,
)

google_agent = ChatGoogleGenerativeAI(model=MODEL, google_api_key=GOOGLE_API_KEY)
instructions = Path(__file__).with_name("fraud_instructions.md")


with open(instructions, "r") as f:
    system_prompt = f.read()

# add_message_to_md_file(
#     file_path=output_file,
#     message=system_prompt,
#     title="System Prompt",
#     )
fraud_message_1 = (
    "Congratulations! You've won a $1000 gift card. Click here to claim your prize."
)
add_message_to_md_file(
    file_path=output_file,
    title="Samples of Fraudulent Messages",
    message=fraud_message_1,
)


messages = [
    SystemMessage(content=system_prompt),
    HumanMessage(content=fraud_message_1),
]

agent_response = google_agent.invoke(messages)

add_message_to_md_file(
    file_path=output_file,
    message=agent_response.text,
    subtitle="Fraud Agent Response",
)
