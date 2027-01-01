import json
import sys
import uuid
from pathlib import Path

import streamlit as st
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

PROJECT_ROOT = Path(__file__).resolve().parents[4]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config import API_KEY, MODEL

INSTRUCTIONS_FILE = Path(__file__).with_name("fraud_instructions.md")
REQUIRED_KEYS = {
    "scam_type",
    "risk_level",
    "scam_detected",
    "reason",
    "recommendation",
}


@st.cache_resource
def get_fraud_agent(api_key: str) -> ChatGoogleGenerativeAI:
    return ChatGoogleGenerativeAI(model=MODEL, google_api_key=api_key)


def parse_analysis(response_text: str | None) -> dict[str, str]:
    if not response_text:
        raise ValueError("The classifier returned an empty response.")

    try:
        analysis = json.loads(response_text)
    except json.JSONDecodeError as error:
        raise ValueError("The classifier did not return valid JSON.") from error

    if not isinstance(analysis, dict) or set(analysis) != REQUIRED_KEYS:
        raise ValueError("The classifier response did not contain the required fields.")
    if not all(isinstance(value, str) for value in analysis.values()):
        raise ValueError("The classifier response fields must all be text.")
    if analysis["risk_level"] not in {"Low", "Medium", "High", "Critical"}:
        raise ValueError("The classifier returned an invalid risk level.")
    if analysis["scam_detected"] not in {"Yes", "No", "Uncertain"}:
        raise ValueError("The classifier returned an invalid scam status.")

    return analysis


def mark_as_spam(message_id: str) -> None:
    for message in st.session_state["messages"]:
        if message.get("id") == message_id:
            message["human_label"] = "Spam"
            return


def mark_as_not_spam(message_id: str) -> None:
    for message in st.session_state["messages"]:
        if message.get("id") == message_id:
            message["human_label"] = "Not Spam"
            return


def render_scam_card(message):
    data = message.get("content", {})
    # Map risk level to Streamlit badge colors
    risk_colors = {"Critical": "red", "High": "red", "Medium": "orange", "Low": "green"}
    risk_color = risk_colors.get(data.get("risk_level", ""), "gray")
    is_scam = data.get("scam_detected", "").lower() == "yes"

    # Main Card Container
    with st.container(border=True):
        # 1. Header & Status Badges
        st.subheader(f"🚨 {data.get('scam_type', 'Unknown Threat')}")

        with st.container(horizontal=True):
            st.badge(
                f"Scam Detected: {data.get('scam_detected')}",
                color="red" if is_scam else "green",
            )
            st.badge(
                f"Risk Level: {data.get('risk_level')}",
                color=risk_color,
            )

        st.divider(gap="small")

        # 2. Reason Section
        st.markdown("**Why this was flagged**")
        st.write(data.get("reason"))

        # 3. Recommendation Callout
        st.markdown("**Recommended Action**")
        if is_scam:
            st.error(data.get("recommendation"), icon="🛡️")
        else:
            st.success(data.get("recommendation"), icon="✅")

        st.divider(gap="small")

        # 4. Grouped Action Buttons
        human_label = message.get("human_label")
        if human_label:
            st.success(f"Human review: marked as {human_label.lower()} for this session.")
        else:

            with st.container(horizontal=True):
               
                st.button(
                            "Mark message as spam",
                            key=f"mark_spam_{message['id']}",
                            icon=":material/report:",
                            on_click=mark_as_spam,
                            args=(message["id"],),
                            type="primary",
                        )
                st.button(
                            "Mark message as not spam",
                            key=f"mark_not_spam_{message['id']}",
                            icon=":material/check_circle:",
                            on_click=mark_as_not_spam,
                            args=(message["id"],),
                            type="secondary",
                        )

def render_assistant_message(message: dict) -> None:
    if message.get("error"):
        st.error(message["content"])
        return

    render_scam_card(message)


def main() -> None:
    st.set_page_config(page_title="ScamGuard message checker")
   
    st.subheader("ScamGuard message checker")
    st.write("Paste a text message to check it for common scam indicators.")
    st.caption(
        "Your message is sent to Google Gemini for analysis. Do not include "
        "passwords, one-time passcodes, or account details."
    )

    st.session_state.setdefault("messages", [])

    with st.sidebar:
        st.header("ScamGuard")
        st.write(
            "This tool uses Google Gemini to analyze messages for common scam "
            "indicators. It classifies messages as 'Spam' or 'Not Spam' and "
            "provides a risk level and recommendations."
        )
        st.divider(gap="small")
        st.write(
            "The model is not perfect. If you believe a message was misclassified, "
            "you can mark it as 'Spam' or 'Not Spam' to help improve the system."
        )
        st.divider(gap="small")
        st.caption(
            "Note: This tool is for educational purposes only. Do not rely solely on "
            "its analysis for critical decisions."
        )
    
        if st.button("Clear conversation", key="clear_conversation"):
            st.session_state["messages"] = []
        

    for message in st.session_state["messages"]:
        with st.chat_message(message["role"]):
            if message["role"] == "assistant":
                render_assistant_message(message)
            else:
                st.markdown(message["content"])  # type: ignore

    if not API_KEY.GOOGLE.value:
        st.warning(
            "Set GOOGLE_API_KEY in the project's .env file or environment "
            "before analyzing messages."
        )

    prompt = st.chat_input(
        "Paste a message to check for scam indicators",
        disabled=not API_KEY.GOOGLE.value,
        submit_mode="disable",
        key="fraud_chat_input",
    )
    if not prompt:
        return

    st.session_state["messages"].append({"role": "user", "content": prompt.strip()})
    with st.chat_message("user"):
        st.markdown(prompt)

    system_prompt = INSTRUCTIONS_FILE.read_text(encoding="utf-8")
    with st.chat_message("assistant"):
        with st.spinner("Checking the message..."):
            response = get_fraud_agent(API_KEY.GOOGLE.value).invoke(
                [
                    SystemMessage(content=system_prompt),
                    HumanMessage(content=prompt),
                ]
            )

        try:
            analysis = parse_analysis(response.text)
        except ValueError as error:
            error_message = f"Analysis unavailable: {error}"
            st.session_state["messages"].append(
                {"role": "assistant", "content": error_message, "error": True}
            )
            st.error(error_message)
        else:
            assistant_message = {
                "id": uuid.uuid4().hex,
                "role": "assistant",
                "content": analysis,
            }
            st.session_state["messages"].append(assistant_message)
            render_assistant_message(assistant_message)


if __name__ == "__main__":
    main()
