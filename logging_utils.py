import logging

from config import OUTPUT_DIR

LOG_FILE = OUTPUT_DIR / "logs" / "llm_calls.log"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    encoding="utf-8",
    force=True,
)


def log_message(prompt, response):
    """Call the Gemini API and respond back with the LLM answer"""
    response_text = response.text
    if response_text is None:
        raise ValueError("Gemini returned no text to log.")

    logging.info(f"Prompt: {prompt}\nResponse: {response_text}\n")
    return response_text

