from config import LESSONS_ROOT


def get_categories():
    return sorted(
        folder.name
        for folder in LESSONS_ROOT.iterdir()
        if folder.is_dir() and get_dates(folder.name)
    )


def get_dates(category):
    category_path = LESSONS_ROOT / category

    return sorted(
        folder.name
        for folder in category_path.iterdir()
        if folder.is_dir() and get_python_files(category, folder.name)
    )


def get_python_files(category, date):
    lesson_directory = LESSONS_ROOT / category / date
    filenames = (
        path.name
        for path in lesson_directory.glob("*.py")
        if path.is_file() and path.name != "__init__.py"
    )
    return sorted(filenames, key=lambda name: (name != "lesson.py", name.casefold()))


def get_output_md_files(lesson_path):
    md_files = sorted(lesson_path.parent.glob("*_class.md"))
    return [
        {
            "name": md_path.name,
            "content": md_path.read_text(encoding="utf-8"),
        }
        for md_path in md_files
        if md_path.is_file()
    ]