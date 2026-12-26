import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent
LESSONS_ROOT = PROJECT_ROOT / "aicoding" / "lessons"

OUTPUT_DIR = PROJECT_ROOT / "output"

load_dotenv(PROJECT_ROOT / ".env")

# Load API keys from environment variables
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPEN_WEATHER_API_KEY = os.getenv("OPEN_WEATHER_API_KEY")

# Set the model to be used for LLM calls
MODEL = "gemini-3.5-flash"
MiniLM_EMBEDDER_MODELS = ["all-MiniLM-L6-v2", "paraphrase-MiniLM-L3-v2"]

# URL for OpenWeatherMap API
OPEN_WEATHER_API_URL = "https://api.openweathermap.org/data/2.5/weather"
