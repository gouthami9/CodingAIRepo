import time
from google import genai
from google.genai import types

from config import GOOGLE_API_KEY, MODEL

client = genai.Client(api_key=GOOGLE_API_KEY)
last_call_time = 0.0


def ask_gemini(contents, tools=None):
    """Send contents to Gemini (optionally with tools), waiting first if we called it less than 15 seconds ago."""
    global last_call_time
    wait = 15 - (time.time() - last_call_time)
    if wait > 0:
        print(f"(waiting {wait:.0f} seconds for the free-tier limit)")
        time.sleep(wait)
    config = None
    if tools:
        config = types.GenerateContentConfig(tools=tools)
    response = client.models.generate_content(
        model=MODEL, contents=contents, config=config
    )
    last_call_time = time.time()
    return response.text