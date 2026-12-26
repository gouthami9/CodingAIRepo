# CodingNinjas AI Lessons

A Streamlit-based workspace for running and reviewing AI and agent-based coding lessons. The application organizes lessons by category and date, displays the selected Python source, runs lesson scripts, and renders generated Markdown output.

The repository also includes a ScamGuard Streamlit example that sends text messages to Google Gemini for fraud detection and structured risk analysis.

## Features

- Browse lessons by category and date
- View lesson source code in the Streamlit interface
- Show the selected category, date, and file name beside the source
- Run Python lessons directly from the viewer
- Preview existing `*_class.md` output without rerunning a lesson
- Adapt source and result panel heights to the window, with independent scrolling and visible run controls
- Launch lesson-specific Streamlit apps in a separate browser window
- Stop an active separate Streamlit app from the lesson viewer
- Generate fraud-scam classifications and safety recommendations
- Save class output and LLM call logs

## Lesson Topics

The included lessons cover:

- Google GenAI client usage
- OpenAI-compatible Gemini API usage
- LangChain agents and tools
- Weather API tool calling
- Prompt templates and chat messages
- Markdown output generation
- Scam/fraud message classification
- Streamlit application integration

## Requirements

- Windows, macOS, or Linux
- Python 3.10 or newer
- A Google Gemini API key
- An OpenWeather API key for weather lessons

Create an isolated Python environment before installing dependencies.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

For Command Prompt:

```bat
.\.venv\Scripts\activate.bat
```

For macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
OPENAI_API_KEY=your_openai_api_key
OPEN_WEATHER_API_KEY=your_openweathermap_api_key
```

`OPENAI_API_KEY` is loaded by the project configuration, but the OpenAI-compatible lesson currently uses `GOOGLE_API_KEY` with Google's OpenAI-compatible Gemini endpoint.

The active model and API URLs are defined in `config.py`.

## Running the Lesson Viewer

From the project root, run:

```bash
streamlit run app.py
```

Then open the local URL shown by Streamlit, normally:

```text
http://localhost:8501
```

Use the sidebar to select:

1. A category
2. A date folder
3. A Python lesson file

Choose **Run selected Python file** for ordinary scripts or **Launch separate Streamlit app** for a lesson that contains a Streamlit interface.

## ScamGuard Example

The ScamGuard example is available as:

```text
aicoding/lessons/December_2026/date_12/fraud_chatbot_streamlitUI.py
```

You can launch it through the lesson viewer or directly:

```bash
streamlit run aicoding/lessons/December_2026/date_12/fraud_chatbot_streamlitUI.py
```

The app:

- Accepts text messages from the user
- Sends them to Gemini for analysis
- Returns a scam type, risk level, explanation, and recommendation
- Allows session-only spam and not-spam labels
- Warns users not to enter passwords or one-time passcodes

ScamGuard is an educational tool and should not replace professional fraud or security review.

## Project Structure

```text
app.py                         Streamlit lesson viewer
config.py                      Paths, environment variables, model, and API settings
lesson_registry.py             Category, date, and lesson discovery
md_file_writer.py              Markdown output helper
logging_utils.py               LLM call logging
utils.py                       Shared Gemini helper
requirements.txt               Python dependencies

aicoding/
  lessons/
    December_2026/
      date_05/
      date_06/
      date_12/
        fraud_chatbot_streamlitUI.py
        fraud_instructions.md
    January_2027/
    undated/

output/
  logs/
    llm_calls.log
```

## Output Files

Lesson scripts write generated responses to Markdown files beside their Python source, such as:

- `*_class.md`
- `chat_bot_output_class.md`

The lesson viewer displays these files as soon as you select the lesson, and refreshes the preview after a run. General logs are stored in `output/logs/llm_calls.log`.
When a report is initialized or cleared, the shared Markdown writer adds one generated timestamp at the top. Headings are separated by blank lines; horizontal dividers are omitted unless a lesson explicitly requests one with `include_divider=True`.

## Adding a Lesson

1. Create a category folder under `aicoding/lessons/`.
2. Add a date folder or use an existing folder such as `undated`.
3. Place the lesson Python file inside that folder.
4. Configure the lesson to write a matching `*_class.md` file with `add_message_to_markdown_file`.
5. Restart the Streamlit app if the lesson viewer does not immediately display the new file.

The viewer discovers lessons automatically. Files named `lesson.py` are shown before other Python files in the selected date folder, and `__init__.py` is ignored.

## Security Notes

- Never commit `.env` or real API keys.
- Keep API keys restricted in the provider console.
- Rotate a key immediately if it is exposed.
- Avoid sending passwords, OTPs, payment details, or other sensitive information to AI services.
