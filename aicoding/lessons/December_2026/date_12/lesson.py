from functools import partial
from pathlib import Path

from config import API_KEY, MODEL
from md_file_writer import add_message_to_markdown_file

from langchain_core.messages import SystemMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

output_file = Path(__file__).with_name("12_dec_class.md")
write_output = partial(add_message_to_markdown_file, file_path=output_file)

# Sample Project to find the fraud messages
write_output(
    file_title="Fraudulent Message Detection",
    clear_file=True,
)

google_agent = ChatGoogleGenerativeAI(
    model=MODEL, google_api_key=API_KEY.GOOGLE.value
)
instructions = Path(__file__).with_name("fraud_instructions.md")


with open(instructions, "r") as f:
    system_prompt = f.read()

# write_output(
#     message=system_prompt,
#     title="System Prompt",
#     )
fraud_message_1 = (
    "Congratulations! You've won a $1000 gift card. Click here to claim your prize."
)
write_output(
    title="Samples of Fraudulent Messages",
    message=fraud_message_1,
)


messages = [
    SystemMessage(content=system_prompt),
    HumanMessage(content=fraud_message_1),
]

agent_response = google_agent.invoke(messages)

write_output(
    message=agent_response.text,
    subtitle="Fraud Agent Response",
)
