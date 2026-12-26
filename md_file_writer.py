from datetime import datetime
import json
from pathlib import Path
from typing import Any, Optional, Union


def add_message_to_markdown_file(
    file_path: Union[str, Path],
    clear_file: bool = False,
    file_title: Optional[str] = None,
    message: Any = None,
    title: Optional[str] = None,
    subtitle: Optional[str] = None,
    include_divider: bool = False,
) -> None:
    """Append Markdown content and format structured JSON as a fenced block."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if clear_file or not path.exists() or path.stat().st_size == 0:
        timestamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %z")
        path.write_text(
            f"# {file_title or 'Lesson Output'}\n\n"
            f"*Generated: {timestamp}*\n\n",
            encoding="utf-8",
        )

    sections = []
    if title:
        sections.append(f"## {title}")
    if subtitle:
        sections.append(f"### {subtitle}" if title else f"## {subtitle}")
    if include_divider:
        sections.append("---")
    if message is not None:
        if isinstance(message, str):
            try:
                parsed_message = json.loads(message)
            except json.JSONDecodeError:
                pass
            else:
                if isinstance(parsed_message, (dict, list)):
                    message = parsed_message
        if isinstance(message, (dict, list)):
            message = (
                "```json\n"
                f"{json.dumps(message, indent=2, ensure_ascii=False, default=str)}\n"
                "```"
            )
        sections.append(str(message))

    if sections:
        with path.open("a", encoding="utf-8") as markdown_file:
            markdown_file.write("\n\n".join(sections) + "\n\n")
