# Set up the Python workshop

Start with the full workshop folder. On GitHub, choose **Code → Download ZIP** and extract it, or clone the repo if you already use Git. Open the extracted folder that contains the workshop README. The [live notebook](trace-and-debug-python/live-python.ipynb) links to exercises elsewhere in this folder.

## Choose how to open the notebook

| Use | Best for | Setup tradeoff |
| --- | --- | --- |
| **Cursor** | Running notebook cells and then working across Python files. You can jump from an import to its definition, set breakpoints, and run a script in the integrated terminal. | You need Python and Jupyter support in the editor and must select the workshop interpreter and notebook kernel. |
| **JupyterLab** | Stepping through a lesson, trying small code changes, and seeing results beside the explanation. It is also a fallback if the editor cannot show the notebook. | You start JupyterLab in a terminal and open it in your browser. Move to Cursor when you want to trace code across the project or debug a standalone script. |

Both routes open the same `.ipynb` and can use the same Python environment. A notebook **kernel** is the Python process that runs the cells. [JupyterLab overview](https://jupyterlab.readthedocs.io/en/stable/getting_started/overview.html)

## Create the workshop environment

[Install uv](https://docs.astral.sh/uv/getting-started/installation/) if you do not already have it. Open a terminal in the workshop folder and run these commands on macOS, Linux, or Windows.

```sh
uv --version
uv venv --python 3.12
```

This creates a `.venv` folder for workshop packages. The following setups both install into that folder. [uv environments](https://docs.astral.sh/uv/pip/environments/)

## Option 1 · Cursor

1. In Cursor, use **File → Open Folder** and open the full workshop folder. Some versions show the app name **Grok Build**. Open a new window and choose the folder again if you previously opened the notebook on its own.
2. Open **Extensions** and check that Jupyter and Python language support are enabled. For source navigation, use the Python language support available in Cursor, such as Cursor Pyright. If Jupyter support is unavailable in your installation, use Option 2. [Cursor extensions](https://docs.grok.com/build/agents-window/help/customization/extensions)
3. In the integrated terminal at the workshop root, install the Python kernel.

   ```sh
   uv pip install --python .venv ipykernel
   ```

4. Open the Command Palette and run **Python: Select Interpreter**. Select the Python in `.venv`. Open [live-python.ipynb](trace-and-debug-python/live-python.ipynb) in the Explorer. In the notebook toolbar, choose **Select Kernel → Python Environments** and select the same `.venv`. Use the headings in **Outline**, or scroll to a section.
5. Read the first exercise, write down your prediction, then select its code cell and press **Shift+Enter**. Look for the result below the cell. If you need to check which Python is running, temporarily enter `import sys; print(sys.executable)` in a new cell. In the integrated terminal, the corresponding commands are:

   ```sh
   .venv/bin/python -c "import sys; print(sys.executable)"
   ```

   In Windows PowerShell:

   ```powershell
   .\.venv\Scripts\python.exe -c "import sys; print(sys.executable)"
   ```

   Both paths should point into the workshop's `.venv`. Use that Python to run the project commands if your terminal uses a different interpreter by default.

### Try Go to Definition

Beside [debug.py](trace-and-debug-python/debug.py), create a temporary file named `try_navigation.py`. Add these two lines.

```python
from debug import second_largest

print(second_largest([2, 9, 5]))
```

Right-click `second_largest` on the import line and choose **Go to Definition**, or place the caret on it and press **F12**. In the tested macOS setup, **⌘-click** on the name also jumped to the function in `debug.py`. Open the whole folder and check that Python language support has finished loading if the editor cannot find the definition. [Code navigation shortcuts](https://code.visualstudio.com/docs/editing/editingevolved#_go-to-definition)

## Option 2 · JupyterLab

From the workshop root, install the browser interface into the same environment.

```sh
uv pip install --python .venv jupyterlab
```

On macOS or Linux, start it with:

```sh
.venv/bin/python -m jupyterlab
```

In Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m jupyterlab
```

Open the local JupyterLab page. In its file browser, open `trace-and-debug-python/live-python.ipynb` and select the Python kernel if prompted. Run the first code cell with **Shift+Enter**. Use JupyterLab's **Table of Contents** to navigate the notebook sections. Stop JupyterLab with **Ctrl+C** in the terminal when finished. [Starting JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/starting.html)

## If you get stuck

- **The notebook is blank in Cursor.** Open a fresh Cursor window on the complete workshop folder, reopen the notebook, and check the kernel. Use JupyterLab if the cell area is still blank.
- **The handouts do not open.** Check that you extracted the entire workshop folder. If you are reading the notebook on GitHub, open the linked pages there or scroll through the notebook preview.
- **Drawing Canvas cannot import Tk.** Check Tk in the same Python you use to start the script with `python -c "import tkinter"`. Try Star Hunt or Data Explorer while you get help with the canvas.
