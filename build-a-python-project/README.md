# Build a Python project you can keep changing

## Day 1 · Choose a project

Follow the [Python setup guide](../python-setup.md), then open a terminal at the workshop root. Try the three previews and pick one to change.

| Project | Run on macOS or Linux | What to try |
| --- | --- | --- |
| Drawing Canvas | `.venv/bin/python build-a-python-project/projects/art.py` | Drag on one side of the center line and see the stroke reflected. Press C or click Clear to start again. |
| Star Hunt | `.venv/bin/python build-a-python-project/projects/star_hunt.py` | Use A or D, then Enter, to move. Collect every star before you run out of moves. |
| Data Explorer | `.venv/bin/python build-a-python-project/projects/data_explorer.py` | Run once and spot the two drinks that meet the threshold. Read the order counts alongside the bars. |

On Windows PowerShell, replace `.venv/bin/python` with `.\.venv\Scripts\python.exe` in these commands. If you already have Python without a workshop environment, use `python3` or `py -3` on Windows instead. If Drawing Canvas cannot import Tk, try either terminal project or follow the [Tk check](../python-setup.md#if-you-get-stuck).

## Example & Use Cases

Drawing Canvas shows how a coordinate rule can make symmetric art. Star Hunt shows how a small change can make the same game easier or harder. Data Explorer shows how a filter changes the answer you get from the same data.

## How to Do It

Make one change below. Predict what will happen before editing, then restart or rerun the project from the same terminal.

| Project | First edit | Two checks |
| --- | --- | --- |
| Drawing Canvas | In `art.py`, change `BRUSH_WIDTH` from 5 to 12. | Both strokes look thicker, and the brush width reads 12. Clear removes the strokes while the center line stays visible. |
| Star Hunt | In `star_hunt.py`, change `MOVE_BUDGET` from 9 to 6. | Move right every turn. With 6 moves you collect 2 of 3 stars. Set it to 7, restart, and try the same route to collect all 3. |
| Data Explorer | In `data_explorer.py`, change `MIN_ORDERS` from 12 to 9. | Banana joins Mango and Pineapple because 9 qualifies. Coconut stays hidden because it has only 6 orders. |

## Day 2 · Build one feature

Choose a small feature. You could display the number of moves used when Star Hunt ends, add a second ink color to the canvas, or count how many drinks matched the filter. Pick just one.

Write the project's input, one rule, and what you expect to see. Choose one normal case and one edge case before editing. Run both checks, and leave a short note on how to run your version and what you would try next.

**Only after trying it yourself**, describe one point where you got stuck. Try “Here is my prediction and what happened. Ask me one debugging question. Don’t write the fix.” Close chat, make the edit yourself and repeat both checks. Save your working file and your run instructions for [Day 3](../solve-a-fresh-python-problem/README.md).

## FAQ

**Can I choose a different project?** Yes. Pick something that can run and show one meaningful rule in a session.

**What if my project already works?** Choose a new input or rule, predict how it should behave, and make the change without following a walkthrough.
