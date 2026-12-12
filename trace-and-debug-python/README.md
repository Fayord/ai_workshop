# Trace and debug Python

## Intro & Setup

The [live Python notebook](live-python.ipynb) has short examples and jump links. For the independent exercise, open [debug.py](debug.py) and run `python3 debug.py` from this folder. Use `py -3 debug.py` on Windows. Work independently with your notes and Python docs.

## Example & Use Cases

For `[2, 9, 5]`, the highest number is 9 and the next distinct number is 5. For `[9, 9, 5]` the answer should still be 5. This kind of bug matters when you rank things such as game scores, where ties are common.

## How to Do It

1. Predict what each line does for `[2, 9, 5]` and `[9, 9, 5]`. Write down the value just before the return.
2. Run both cases. Put the unexpected case in an assertion inside the bottom block, for example `assert second_largest([9, 9, 5]) == 5`. Run it before editing the function so you can see it fail.
3. Fix the function. Check the normal case, the tie, `[4, 4]` which should return `None`, and `[-4, -9, -1]` which should return `-4`.
4. Explain what caused the bug, how the fix handles it, and why the other cases still work.

**125%** Add the empty list and a single-number list. Explain why both should return `None`.

**150%** Extend the function to accept an argument `rank`. Choose how to handle invalid ranks. Write examples before changing the code.

## FAQ

**The script still prints 5. Where is the bug?** The supplied example has no ties. Try the second input yourself.

**What does a successful assertion print?** Nothing. A failing assertion stops the program and points at the line that failed.
