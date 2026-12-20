# Water and Stock Trading

Open [live-python.ipynb](live-python.ipynb) after [setup](../python-setup.md). Keep [water_view.py](water_view.py) beside it. The diagrams use a short list so you can trace every move. Work through one day at a time. No LeetCode account is required.

**Set up your tutor.** Find “Build your Python tutor” just after the sliders. Save the instructions in your own assistant or Notes. Test in a new chat, then close it. Practice for 20 minutes independently, take up to 5 minutes for one hint, and rebuild for 10 minutes with help closed. Keep a note of your prediction, hypothesis, help and test.

**Timed checks.** Set aside 15, 20 and 30 minutes on Days 1, 2 and 3. Close the notebook, chat and notes. Work on paper or in a blank editor with AI completion disabled. Submit before opening any feedback. The instructor supplies each prompt separately.

**Use the hints in order.** State the rule out loud and solve a tiny example on paper. Try brute force, then open one **Hint** at a time in the notebook. Keep your slow method and test a faster one against it. If the preview shows all hints at once, open the notebook in JupyterLab. For Day 3, save the independent Water attempt before opening the review.

| Day | Water with the instructor | Prices on your own |
| --- | --- | --- |
| 1 | Predict a pair, draw the area and implement the full search. Find a counterexample to the two-tallest guess. | Try every legal trade, then compare with a single pass. Show why dates matter. |
| 2 | Justify skipping pairs. Compare both methods. Draw each depth above solid bars. | Repeat transactions. Test a falling market and two separate rises. |
| 3 | Request the new constraint. Write a slow baseline, test an edge and explain the faster method. | Add one day of rest after a sale. If ahead, replace the cooldown with a two-trade cap. |

**If you get stuck**, fix one wall or trace three prices by hand. Keep a table with indices, decision and best result so far. Predict the next row before touching the keyboard.

**If you finish early**, count comparisons on small inputs and predict the cost for 100,000 walls. Do not time a full quadratic run at that size. Explain why matching on small cases helps you catch bugs but cannot prove correctness.

**Before you leave**, save code, tests and an example that challenged your first idea. Reopen the notebook and run your completed cells in order. Note any hint and explain how you verified it.

[Back to the workshop](../README.md)
