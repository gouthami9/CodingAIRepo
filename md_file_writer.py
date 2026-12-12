from pathlib import Path


def add_message_to_md_file(
    file_path,
    clear_file=False,
    File_title=None,
    message=None,
    title=None,
    subtitle=None,
):
    """
    Appends title, subtitle, and message to a Markdown file
    only when they are provided.
    """
    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    if clear_file:
        with file_path.open("w", encoding="utf-8") as md_file:
            md_file.write(f"# {File_title}\n\n")  # Add a title to the markdown file

    with file_path.open("a", encoding="utf-8") as md_file:

        if title:
            md_file.write(f"## {title}\n\n")

        if subtitle:
            md_file.write(f"### {subtitle}\n\n")

        if message:
            md_file.write(f"{message}\n\n")
