# Trace and debug Python

## Day 1 · Predict before you run

Open the [live Python notebook](live-python.ipynb) in Cursor or JupyterLab. Use the Outline, Table of Contents or numbered headings. If the kernel won’t start, read the examples together and write your predictions on paper. Then [choose a project](../build-a-python-project/README.md).

## Day 2 · Find a bug independently

Close AI chat and turn off AI completion. Use your notes and Python docs. Open [debug.py](debug.py) and run it from the **workshop root**.

- macOS or Linux with the workshop environment — `.venv/bin/python trace-and-debug-python/debug.py`
- Windows PowerShell — `.\.venv\Scripts\python.exe trace-and-debug-python/debug.py`
- With a working Python installation and no workshop environment, use `python3 trace-and-debug-python/debug.py` or `py -3 trace-and-debug-python/debug.py` on Windows.

## Example & Use Cases

For `[2, 9, 5]`, the highest number is 9 and the next distinct number is 5. For `[9, 9, 5]` the answer should still be 5. This kind of bug matters when you rank things such as game scores, where ties are common.

## How to Do It

1. Predict what each line does for `[2, 9, 5]` and `[9, 9, 5]`. Write down the value just before the return.
2. Run both cases. Put the unexpected case in an assertion inside the bottom block, for example `assert second_largest([9, 9, 5]) == 5`. Run it before editing the function so you can see it fail. Look below the printed 5 for an `AssertionError`.
3. Fix the function. Check the normal case, the tie, `[4, 4]` which should return `None`, and `[-4, -9, -1]` which should return `-4`.
4. Explain what caused the bug, how the fix handles it, and why the other cases still work. Then [build your own feature](../build-a-python-project/README.md).

## FAQ

**The script still prints 5. Where is the bug?** The supplied example has no ties. Try the second input yourself.

**What does a successful assertion print?** Nothing. A failing assertion stops the program and points at the line that failed.
