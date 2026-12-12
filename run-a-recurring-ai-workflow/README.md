# Run and manage a recurring AI workflow

## Intro & Setup

Use the prompt builder in the [downloadable Everyday AI lab](../verify-a-sales-briefing/sales-lab.html) or write your own prompt. Choose a repeatable task you already do, such as checking for a missing weekly report, preparing meeting follow-ups, or building a short news brief. Pick one source set and one output destination. Start with sample data and inspect what the assistant can access and change.

## Example & Use Cases

Each Monday, a briefing checks for two agreed reports, names anything missing, and links to its sources. You can review the result and follow up yourself.

## How to Do It

1. Write a card with the goal, approved sources, trigger and timezone, expected output, delivery destination, and what you will verify or do yourself.
2. Run the workflow once manually. Check at least two facts and one missing-input case. Correct the instructions if it guesses.
3. If your tool supports scheduling and you want an automatic run, set it up with the agreed timezone and destination. Observe one scheduled test, confirm the result, and practice pausing it. A manual workflow is ready once you can repeat it yourself. Automatic scheduling is proven when you have seen it run.
4. Demonstrate what information the workflow can read, what actions it can take, and where to pause it or revoke access. Explain how you will spot an old, missing, or incorrect result.

**125%** Add an exception condition such as reporting only when a source is missing after a cutoff. Test it on both sides of the cutoff.

**150%** Create a second test run with delayed or inconsistent input. Show what reaches you and how you would handle a failed or repeated notification.

## FAQ

**Do I need to connect my email?** You can use a document, a public source, or a manual input when that fits the task. Connect accounts only when the access is useful and you understand what it grants.

**How do I know the schedule works?** See a run happen and verify its result in the intended destination. A manually generated preview verifies the prompt.
