# Build a Python project you can keep changing

## Intro & Setup

From this folder run one of these commands. On Windows, use `py -3` in place of `python3`.

| Project | Run | First change |
| --- | --- | --- |
| Drawing canvas | `python3 projects/art.py` | Change the brush width. Drag to draw and press C to clear. |
| Star hunt | `python3 projects/star_hunt.py` | Change the move budget. Use A/D then Enter to move. |
| Data explorer | `python3 projects/data_explorer.py` | Change the threshold and explain which rows disappear. |

The drawing canvas opens its own window. If Tk is unavailable, try one of the terminal projects while you get help with setup.

## Example & Use Cases

A canvas that mirrors each stroke gives you a way to make symmetrical art. A star hunt gives you an adjustable game rule. The data explorer shows how a simple filter helps someone answer a question about a small dataset.

## How to Do It

1. Try the previews, then pick one or propose your own small project. Write what it takes as input, the rule it follows, and what you see as output.
2. Make the first change in the table. Run the code before and after. Explain which line changed the result.
3. Pick one feature to build yourself. Describe two checks before you edit. For example, a new game rule should apply at the target and have no effect everywhere else.
4. Make the change, run both checks, and add a short note with how to run your project and the next feature you would try.

**Separate AI practice.** After an independent attempt, ask AI for a hint on one specific step or for two tests for your rule. Decide which help to use, run the checks yourself, and explain the change in your own words.

**125%** Add a feature someone can try. Toggle the mirror, add a blocker in Star Hunt, or allow a second filter in the explorer.

**150%** Make the project useful or interesting to another person. Save drawings, add multiple levels, or load a CSV. Give them a short test script and improve one thing after watching them try it.

## FAQ

**Can I choose a different project?** Yes. Pick something that can run and show one meaningful rule in a session.

**What if my project already works?** Choose a new input or rule, predict how it should behave, and make the change without following a walkthrough.
