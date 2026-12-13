# Delegate an everyday task to AI

## Intro & Setup

Open an assistant you can use. From the [fictional reports in plain text](../verify-a-sales-briefing/fixtures/mock-inbox.txt), copy only the two emails for **8 December 2026**. You can paste them into chat without connecting an inbox.

## Example & Use Cases

A shop owner wants to know how many orders came in and how much the shop sold across two delivery platforms. The assistant prepares a short table showing where each number came from. The owner checks the numbers before using them.

## How to Do It

1. Paste this starter prompt into your assistant. Put the two reports below it and run it.

   ```text
   Prepare a sales briefing for the shop owner for 8 December 2026 (Asia/Bangkok).
   Use only the fictional reports below. Expect one report from GrabFood and one from LINE MAN.
   Give one row per platform with completed orders, gross order sales before fees in THB,
   and the report reference. Match the business date inside each report.
   Give a combined total only if both sources are present. Flag a missing source and label
   any known figures as a confirmed subtotal. Return the briefing in this chat for my review.
   ```

2. Open both source reports. Check that each row uses the right business date and gross-sales field, then add the two order counts yourself. If the result omits a source or uses the wrong field, revise the prompt and run it again.
3. Explain the instruction you think made the most difference. Keep your prompt for [the missing-report exercise](../verify-a-sales-briefing/).

**125%** Change a constraint mid-task. Ask for a revision and confirm it retains the facts that remain relevant.

**150%** Compare two solutions against the same criteria. Explain which task you would delegate to AI and which decision you would keep for yourself.

## FAQ

**Why ask for sources?** A source lets you check a fact and decide whether the assistant interpreted it correctly.

**What if the assistant sounds certain?** Check the original. Ask it which parts were inferred and which were stated in the material.
