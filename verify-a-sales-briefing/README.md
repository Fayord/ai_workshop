# Verify an AI sales briefing

## Intro & Setup

Download [the HTML lab](sales-lab.html) and open it in a browser to switch dates and inspect source messages. Then open [the mock inbox](fixtures/mock-inbox.json). Copy the three fictional messages into an assistant as text, or use the matching messages if the instructor has prepared a demo mailbox. This exercise uses two reporting sources and two business dates.

## Example & Use Cases

The 8 December reports cover both delivery platforms. The 9 December reports cover GrabFood only. A useful brief distinguishes the combined total on the complete date from the confirmed subtotal on the incomplete date.

## How to Do It

1. Give the assistant the three messages. Set the business timezone to Asia/Bangkok and name GrabFood and LINE MAN as the expected sources.
2. Ask for completed orders and gross sales before platform fees per date and platform. Request source references, a list of missing reports, and a combined total only when both reports are present.
3. Recalculate one total yourself. Open a source for each platform and confirm the assistant used the business date and the gross-sales field.
4. Decide how you would follow up on a missing report. Ask for a proposed next action for your review.

Checkpoints for this fixture: 8 December has **29 completed orders and THB 4,000** across both platforms. 9 December has **15 confirmed orders and THB 2,050 from GrabFood**, with LINE MAN missing.

**125%** Paste a duplicate report and ask the assistant to count each source once. Verify the result against the original.

**150%** Provide two conflicting versions of a fictional report. Ask for an exception summary that cites both. Define what evidence would justify selecting a version.

## FAQ

**Does a missing report mean zero sales?** Treat it as unknown until you have evidence.

**Can I add a payout amount to gross sales?** Compare the same metric for the same business date. Payout and gross sales answer different questions.
