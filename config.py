import os
from enum import Enum
from pathlib import Path

from dotenv import load_dotenv


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent
LESSONS_ROOT = PROJECT_ROOT / "aicoding" / "lessons"
OUTPUT_DIR = PROJECT_ROOT / "output"


# Load environment variables
load_dotenv(PROJECT_ROOT / ".env", override=False)


class API_KEY(Enum):
    GOOGLE = os.getenv("GOOGLE_API_KEY")
    OPENAI = os.getenv("OPENAI_API_KEY")
    OPEN_WEATHER = os.getenv("OPEN_WEATHER_API_KEY")
    PINECONE = os.getenv("PINECONE_API_KEY")


# Model configuration
MODEL = os.getenv("MODEL", "gemini-3.5-flash")


# External service configuration
OPEN_WEATHER_API_URL = "https://api.openweathermap.org/data/2.5/weather"
PINECONE_INDEX_NAME = "coffee-guide"


class MiniLM_EMBEDDER_MODELS(str, Enum):
    ALL_MINILM = "all-MiniLM-L6-v2"
    PARAPHRASE_MINILM = "paraphrase-MiniLM-L3-v2"

