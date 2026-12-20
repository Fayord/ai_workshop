# Set up the Python workshop

The [Python logic notebook](trace-and-debug-python/live-python.ipynb) covers all three days. The diagrams need the helper file in the same folder.

Use **Code → Download ZIP** and extract the folder, or clone it once. A fork is optional. Keep your own copy for edits.

```sh
git clone --depth 1 https://github.com/Fayord/ai_workshop.git
cd ai_workshop
```

Open a terminal at the folder containing this guide. [Install uv](https://docs.astral.sh/uv/getting-started/installation/) if needed. Prepare the environment before class while online.

```sh
uv venv --python 3.12
uv pip install --python .venv jupyterlab ipykernel ipywidgets
```

## Cursor

Open the whole folder. Enable Python and Jupyter support. Choose **Python: Select Interpreter** from the command palette and select the workshop `.venv`. Open [live-python.ipynb](trace-and-debug-python/live-python.ipynb). In **Select Kernel**, choose the same environment. Turn off AI completion during independent attempts.

## JupyterLab

From the workshop folder on macOS or Linux run

```sh
.venv/bin/python -m jupyterlab
```

In Windows PowerShell run

```powershell
.\.venv\Scripts\python.exe -m jupyterlab
```

Open **trace-and-debug-python → live-python.ipynb**. The helper `water_view.py` must be beside the notebook. Use the table of contents to find the day. Press **Shift+Enter** to run a cell. Stop the server with **Ctrl+C** in your terminal when finished.

## Two spaces for practice and tests

For practice, prepare the notebook and a private note or tutor with the instructions below the sliders. Reopen the tutor in a fresh chat and check that it asks for your attempt. For tests, close the notebook and all chat windows. Use a blank Python file with AI completion off or paper. Keep the first submission separate from later edits.

## Check before class

- Find **Day 1 | Can you beat your first guess?**. Click the first code cell beginning with `from water_view import explore, show`. Predict the area, press **Shift+Enter** and look for seven positions and a blue rectangle.
- Click the code cell containing `explore(heights)`, press **Shift+Enter** and drag either handle. The area should change. Stop here for the setup check.
- If widgets do not appear, edit the two indices in `show(heights, 0, 6)` and rerun. In JupyterLab use a fresh kernel after installing packages.
- If the helper is missing, open the complete extracted folder. If a notebook opens at the repository root, run `%cd trace-and-debug-python` once in a separate cell, then retry the import.
- If you see “Your turn”, a starter still needs your code. Rerun its definition and check after editing. After a kernel restart, run from the top to restore the helper functions.
- No kernel available? Draw seven heights on paper and mark each pair. Write the loop and tests, then verify them with the instructor.

[Back to the workshop](README.md)
