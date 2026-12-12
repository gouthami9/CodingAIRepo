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
    get_output_md_state,
)
from config import LESSONS_ROOT, PROJECT_ROOT


def run_python_file(file_path):
    module_path = file_path.resolve().relative_to(PROJECT_ROOT.resolve()).with_suffix("")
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
    st.title("AICoding Lessons")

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

    code_column, output_column = st.columns(2)

    with code_column:
        st.subheader("Selected file")
        if lesson_path is None:
            st.info("Select a category, date, and Python file from the sidebar.")
        else:
            st.code(lesson_path.read_text(encoding="utf-8"), language="python")

    with output_column:
        st.subheader("Run or open")
        if lesson_path is None:
            st.info("Select a Python file first.")
        else:
            lesson_key = str(lesson_path.resolve())
            if is_streamlit_app(lesson_path):
                current_app = st.session_state.get("separate_streamlit_app")
                is_running = (
                    current_app is not None
                    and current_app["process"].poll() is None
                )
                if not is_running and st.button(
                    "Launch separate Streamlit app", key="launch_streamlit"
                ):
                    try:
                        with st.spinner("Starting the Streamlit app..."):
                            start_streamlit_app(lesson_path)
                    except (OSError, RuntimeError) as error:
                        st.error(f"Could not start the Streamlit app: {error}")

                current_app = st.session_state.get("separate_streamlit_app")
                if current_app is not None and current_app["process"].poll() is None:
                    if current_app["path"] == lesson_key:
                        app_url = f"http://127.0.0.1:{current_app['port']}"
                        button1,button2 = st.columns(2)
                        with button1:
                            st.link_button("Open in a new tab", app_url)
                        with button2: 
                            if st.button("Stop separate app", key="stop_streamlit"):
                                                try:
                                                    current_app["process"].terminate()
                                                except OSError as error:
                                                    st.warning(f"The app may already have stopped: {error}")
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
                if st.button("Run selected Python file", key="run_python_file"):
                    try:
                        previous_md_state = get_output_md_state(lesson_path)
                        run_result = run_python_file(lesson_path)
                        st.session_state["lesson_run"] = {
                            "path": lesson_key,
                            "returncode": run_result.returncode,
                            "stdout": run_result.stdout,
                            "stderr": run_result.stderr,
                            "markdown": get_output_md_files(
                                lesson_path,
                                previous_state=previous_md_state,
                            ),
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

                run_state = st.session_state.get("lesson_run")
                # Messages Section
                if not run_state or run_state["path"] != lesson_key:
                    st.info("Run this file to see its console and Markdown output.")
                elif "error" in run_state:
                    st.error(run_state["error"])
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
                    if run_state["stderr"]:
                        st.markdown("**Errors and warnings**")
                        st.code(run_state["stderr"])

                    if run_state["markdown"]:
                        for output_file in run_state["markdown"]:
                            st.subheader(output_file["name"])
                            st.markdown(output_file["content"])
                    elif run_state["returncode"] == 0:
                        st.warning(
                            "The file finished, but no new *_class.md file was found "
                            "beside it."
                        )

if __name__ == "__main__":
    main()
