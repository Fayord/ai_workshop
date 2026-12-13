# Verify an AI sales briefing

## Intro & Setup

Bring your prompt from [Delegate an everyday task to AI](../delegate-an-ai-task/). Open the [fictional reports in plain text](fixtures/mock-inbox.txt). Use those emails or the matching marked messages from the instructor's demo inbox.

For the offline lab, go to the [repository home](../), choose **Code → Download ZIP**, and extract the archive. Open `verify-a-sales-briefing/sales-lab.html` from the extracted folder in your browser. Use the date buttons and expand a source email. You can do the exercise from the plain-text reports if you cannot open the lab.

## Example & Use Cases

The 8 December reports cover both delivery platforms. The 9 December reports cover GrabFood only. A useful brief distinguishes the combined total on the complete date from the confirmed subtotal on the incomplete date.

## How to Do It

1. Add the 9 December GrabFood message to the two 8 December messages. Change your prompt to cover **8 and 9 December 2026** in Asia/Bangkok.
2. Ask for completed orders and gross sales before platform fees per date and platform, with each report reference. Request missing reports by date and a combined total only for a date with both reports. Run the revised prompt on all three messages.
3. Recalculate one total yourself. Open a source for each platform and confirm the assistant used the business date and the gross-sales field.
4. Decide how you would follow up on a missing report. Ask for a proposed next action for your review.

Checkpoints for this fixture: 8 December has **29 completed orders and THB 4,000** across both platforms. 9 December has **15 confirmed orders and THB 2,050 from GrabFood**, with LINE MAN missing.

Use your checked prompt to [build a recurring workflow](../run-a-recurring-ai-workflow/).

**125%** Paste a duplicate report and ask the assistant to count each source once. Verify the result against the original.

**150%** Provide two conflicting versions of a fictional report. Ask for an exception summary that cites both. Define what evidence would justify selecting a version.

## FAQ

**Does a missing report mean zero sales?** Treat it as unknown until you have evidence.

**Can I add a payout amount to gross sales?** Compare the same metric for the same business date. Payout and gross sales answer different questions.
