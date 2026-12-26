import ast
import socket
import subprocess
import sys
import time
from urllib.request import urlopen

import streamlit as st

from lesson_registry import (
    get_categories,
    get_dates,
    get_python_files,
    get_output_md_files,
)
from config import LESSONS_ROOT, PROJECT_ROOT


def run_python_file(file_path):
    module_path = (
        file_path.resolve().relative_to(PROJECT_ROOT.resolve()).with_suffix("")
    )
    module_name = ".".join(module_path.parts)

    return subprocess.run(
        [sys.executable, "-m", module_name],
        cwd=str(PROJECT_ROOT),
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )


def is_streamlit_app(file_path):
    tree = ast.parse(file_path.read_text(encoding="utf-8"), filename=str(file_path))
    return any(
        (
            isinstance(node, ast.Import)
            and any(alias.name == "streamlit" for alias in node.names)
        )
        or (
            isinstance(node, ast.ImportFrom)
            and node.module is not None
            and node.module.split(".")[0] == "streamlit"
        )
        for node in ast.walk(tree)
    )


def get_available_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
        listener.bind(("127.0.0.1", 0))
        return listener.getsockname()[1]


def wait_for_streamlit_app(process, port):
    health_url = f"http://127.0.0.1:{port}/_stcore/health"
    deadline = time.monotonic() + 20

    while process.poll() is None and time.monotonic() < deadline:
        try:
            with urlopen(health_url, timeout=0.5) as response:
                if response.read().strip() == b"ok":
                    return
        except OSError:
            time.sleep(0.25)

    raise RuntimeError("The Streamlit app did not become ready within 20 seconds.")


def start_streamlit_app(file_path):
    current_app = st.session_state.get("separate_streamlit_app")
    if current_app is not None and current_app["process"].poll() is None:
        if current_app["path"] == str(file_path.resolve()):
            return
        raise RuntimeError("Stop the currently running Streamlit app first.")

    port = get_available_port()
    process = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            str(file_path),
            "--server.address=127.0.0.1",
            f"--server.port={port}",
            "--server.headless=true",
        ],
        cwd=str(PROJECT_ROOT),
    )
    try:
        wait_for_streamlit_app(process, port)
    except (OSError, RuntimeError):
        if process.poll() is None:
            process.terminate()
        raise

    st.session_state["separate_streamlit_app"] = {
        "path": str(file_path.resolve()),
        "port": port,
        "process": process,
    }


def main():
    st.set_page_config(page_title="AICoding Lessons", layout="wide")
    hide_header_style = """
        <style>
            .st-key-lesson-source-panel,
            .st-key-lesson-output-panel {
                height: calc(100vh - 250px) !important;
                height: calc(100dvh - 250px) !important;
                min-height: 0 !important;
                flex: 0 0 auto !important;
                overflow-y: auto !important;
            }
            .stMainBlockContainer .block-container{
            padding: 3rem 1rem !important
            }
            .st-key-lesson-breadcrumb > [data-testid="stElementContainer"]:nth-child(2),
            .st-key-lesson-breadcrumb > [data-testid="stElementContainer"]:nth-child(4) {
                flex: 0 0 12px !important;
                min-width: 0 !important;
            }
            .st-key-lesson-breadcrumb > [data-testid="stElementContainer"]:nth-child(2) span[aria-label="chevron_right icon"],
            .st-key-lesson-breadcrumb > [data-testid="stElementContainer"]:nth-child(4) span[aria-label="chevron_right icon"] {
                font-size: 12px !important;
            }
        </style>
    """
    st.html(hide_header_style)
    st.header("AICoding Lessons")

    lesson_path = None
    with st.sidebar:
        st.header("Navigation")
        category = st.pills(
            "Select Category",
            options=get_categories(),
            selection_mode="single",
            key="category_selector",
        )
        if category is not None:
            dates = get_dates(category)
            date = st.pills(
                "Select Date",
                options=dates,
                selection_mode="single",
                key=f"date_{category}",
            )
            if date is not None:
                filenames = get_python_files(category, date)
                filename = st.selectbox(
                    "Select Python file",
                    options=filenames,
                    format_func=lambda name: name.replace("_", " ").removesuffix(".py"),
                    key=f"file_{category}_{date}",
                )
                lesson_path = LESSONS_ROOT / category / date / filename

    lesson_key = str(lesson_path.resolve()) if lesson_path is not None else None
    is_lesson_streamlit_app = (
        lesson_path is not None and is_streamlit_app(lesson_path)
    )

    show_code = False
    if lesson_path is not None:
        relative_path = lesson_path.relative_to(LESSONS_ROOT)
        selected_category, selected_date = relative_path.parts[:2]
        details_column, action_column = st.columns(
            [2, 1], vertical_alignment="center"
        )
        with details_column:
            with st.container(
                horizontal=True,
                vertical_alignment="center",
                gap=None,
                key="lesson-breadcrumb",
            ):
                st.badge(
                    selected_category,
                    icon=":material/folder:",
                    color="blue",
                )
                st.markdown(":material/chevron_right:", width=12)
                st.badge(
                    selected_date,
                    icon=":material/calendar_today:",
                    color="violet",
                )
                st.markdown(":material/chevron_right:", width=12)
                st.badge(
                    lesson_path.name,
                    icon=":material/description:",
                    color="green",
                )
        with action_column:
            code_control_column, action_button_column = st.columns(
                [1, 2], vertical_alignment="center"
            )
            with code_control_column:
                show_code = st.toggle(
                    "Show code",
                    key="show_lesson_code",
                    value=False,
                    help="Open the lesson source panel.",
                )
            with action_button_column:
                if is_lesson_streamlit_app:
                    current_app = st.session_state.get("separate_streamlit_app")
                    is_running = (
                        current_app is not None
                        and current_app["process"].poll() is None
                    )
                    if not is_running and st.button(
                        "Launch app",
                        key="launch_streamlit",
                        type="primary",
                        icon=":material/open_in_new:",
                        width="stretch",
                        help="Launch the selected Streamlit lesson in a separate app.",
                    ):
                        try:
                            with st.spinner("Starting the Streamlit app..."):
                                start_streamlit_app(lesson_path)
                        except (OSError, RuntimeError) as error:
                            st.error(f"Could not start the Streamlit app: {error}")
                elif st.button(
                    "Run Python file",
                    key="run_python_file",
                    type="primary",
                    icon=":material/play_arrow:",
                    width="stretch",
                    help="Run the selected Python file.",
                ):
                    try:
                        run_result = run_python_file(lesson_path)
                        st.session_state["lesson_run"] = {
                            "path": lesson_key,
                            "returncode": run_result.returncode,
                            "stdout": run_result.stdout,
                            "stderr": run_result.stderr,
                        }
                    except subprocess.TimeoutExpired as error:
                        st.session_state["lesson_run"] = {
                            "path": lesson_key,
                            "error": f"File exceeded the 120-second timeout: {error}",
                        }
                    except OSError as error:
                        st.session_state["lesson_run"] = {
                            "path": lesson_key,
                            "error": f"Could not run the selected file: {error}",
                        }

    if show_code and lesson_path is not None:
        code_column, output_column = st.columns([1, 1.15], gap="medium")
        with code_column:
            with st.container(
                height="content", border=True, key="lesson-source-panel"
            ):
                st.markdown(":material/code: **Code**")
                st.code(lesson_path.read_text(encoding="utf-8"), language="python")
    else:
        output_column = st.container()

    with output_column:
        if lesson_path is None:
            st.caption("Choose a lesson from the sidebar to preview its output.")
        elif is_lesson_streamlit_app:
            if lesson_path is not None:
                current_app = st.session_state.get("separate_streamlit_app")
                if current_app is not None and current_app["process"].poll() is None:
                    if current_app["path"] == lesson_key:
                        app_url = f"http://127.0.0.1:{current_app['port']}"
                        button1, button2 = st.columns(2)
                        with button1:
                            st.link_button("Open in a new tab", app_url)
                        with button2:
                            if st.button("Stop separate app", key="stop_streamlit"):
                                try:
                                    current_app["process"].terminate()
                                except OSError as error:
                                    st.warning(
                                        f"The app may already have stopped: {error}"
                                    )
                                st.session_state.pop("separate_streamlit_app", None)
                                st.rerun()
                        st.iframe(
                            app_url,
                            height=750,
                            alt=f"{lesson_path.stem} Streamlit app",
                        )
                    else:
                        st.info(
                            "Stop the currently running Streamlit app before "
                            "launching this file."
                        )

                elif current_app is not None:
                    st.error(
                        "The separate app has stopped. Check the lesson viewer "
                        "terminal for its error."
                    )
                    st.session_state.pop("separate_streamlit_app", None)
        else:

            run_state = st.session_state.get("lesson_run")
            markdown_outputs = get_output_md_files(lesson_path)
            with st.container(
                height="content",
                border=True,
                gap="small",
                key="lesson-output-panel",
            ):
                st.markdown(":material/description: **Output**")
                if not run_state or run_state["path"] != lesson_key:
                    if not markdown_outputs:
                        st.info(
                            "No Markdown output file exists yet. Run this file "
                            "to generate it."
                        )
                elif "error" in run_state:
                    st.error(
                        "File could not be run. Expand Errors and warnings for details."
                    )
                else:
                    if run_state["returncode"] != 0:
                        st.error(
                            f"File failed with exit code {run_state['returncode']}."
                        )
                    else:
                        st.success("File finished.")

                    if run_state["stdout"]:
                        st.markdown("**Console output**")
                        st.code(run_state["stdout"])

                if run_state and run_state["path"] == lesson_key:
                    run_error = run_state.get("error")
                    stderr = run_state.get("stderr")
                    if run_error or stderr:
                        with st.expander(
                            "Errors and warnings",
                            expanded=False,
                            icon=":material/warning:",
                        ):
                            if run_error:
                                st.markdown("**Run error**")
                                st.code(run_error)
                            if stderr:
                                if run_error:
                                    st.markdown("**Standard error**")
                                st.code(stderr)

                if markdown_outputs:
                    for index, output_file in enumerate(markdown_outputs):
                        if index:
                            st.space("small")
                        st.markdown(output_file["content"])
                elif run_state and run_state["path"] == lesson_key:
                    st.info("No *_class.md output file was found beside this file.")


if __name__ == "__main__":
    main()
