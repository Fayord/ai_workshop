# Day 2 · Check a shop’s sales briefing

In the [shopping comparison](../delegate-an-ai-task/README.md), a shipping date didn’t tell you when a package would arrive. Here, one report can’t tell you how much two platforms sold.

1. Open the [three fictional emails](fixtures/mock-inbox.txt). Write down which platforms reported on each business date. Predict which day can have a combined total.
2. Start a fresh chat. Paste the request below followed by **all three emails**. If chat is unavailable, make the table yourself.

   ```text
   Use only the pasted reports for 8 and 9 December 2026 (Asia/Bangkok).
   Expect GrabFood and LINE MAN each day. Use the business date inside each
   report. Give a row per date and platform with completed orders, gross sales
   before fees in THB and the report reference. Flag missing reports.
   Combine totals only for a complete day. Otherwise give a confirmed subtotal.
   Leave any follow-up to me.
   ```

3. Find each cited reference in the original emails. Add the figures for the complete day yourself. If a platform is missing, explain why its sales can’t be treated as zero.
4. Check your answer in the offline lab. Extract the workshop ZIP and open `verify-a-sales-briefing/sales-lab.html` in a browser. Switch dates and expand each email. The lab shows a worked example from the files. It doesn’t contact an AI service.

<details>
<summary>Check your figures if you can’t open the lab</summary>

On 8 December both platforms reported 29 orders in total and THB 4,000 in gross sales. On 9 December GrabFood reported 15 orders and THB 2,050. LINE MAN is missing, so the full total is unknown.

</details>

Before you close the lab, name a decision that should wait for more evidence. Return to the [daily agenda](../README.md) or [save a reusable workflow](../run-a-recurring-ai-workflow/README.md).
