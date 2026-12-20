# Everyday AI | A household budget, a trip and a shop

Use your own copy of each fictional file. You make the decision. The assistant helps check the details. Keep personal statements and real customer records out of this exercise.

## Start with your own expense logger

[Follow six steps on a phone or laptop](log.md). Test access to your practice sheet, answer five questions, save a Log skill and verify your first receipt. Return here to check a separate household budget. Leave the practice rows in My Log.

## Set up the three case studies

1. Download the workbook for the day. If GitHub shows a preview, select **Download raw file**. On a computer, open Google Sheets and use **File → Import → Upload** to create a new spreadsheet. Alternatively upload the workbook to Drive, open with Sheets and choose **File → Save as Google Sheets**. Use short names like `01-Spending`. Keep the files restricted. On a phone, use [the phone guide](../phone.md).
2. In ChatGPT, find **Google Drive** under **Settings → Apps** or **Plugins**. Choose Connect if available and review the permissions yourself. Skip the connection if you prefer. Start a chat, select Drive from the tools menu or type `@Google Drive` if offered. Select your workshop file by name or paste its Drive link. Ask for the tab name, one receipt ID and the amount on that row. Check them against Sheets.
3. If the file is missing, restricted or out of date, reselect it once. Then copy only the required rows into chat. A pasted table is a snapshot. Paste fresh rows after each change. Never make a file public to fix access. Any text assistant can use the [short examples](../phone.md).

## Day 1 | Where did the money go?

Open [01-Spending](01-Spending.xlsx). A family wants to reserve the unused portion of its November spending limit for a trip. Can you trust the dashboard?

1. Study **Ledger** first. Each row is a record from an export. A receipt ID identifies one transaction. Estimate the total and mark one row you would check before counting it. Find an internal transfer, a refund and an item that looks out of place.
2. Open **Dashboard**. Trace C7 to the Spent column. Click C12 to inspect the Food formula. Explain what changes the chart and what changes the total. Predict the effect of moving a transaction between categories.
3. Ask the assistant to review the data. Do the arithmetic for one category yourself.

```text
Use only 01-Spending. List repeated receipt IDs and possible category errors.
Show the rows behind each claim. Separate transfers, refunds and spending.
What should I verify before changing anything? Leave the file unchanged.
```

4. Check the receipt log below before editing. In Ledger column H, change only a confirmed extra copy from Keep to Exclude. In column E, correct the category using a name from the dashboard. Leave the original charge amounts intact. Inspect the chart and confirm that Unmapped spending is zero.
5. Change the first lunch from 110 to 210. Predict and verify the difference in C8. Restore 110. Record your checked C8 and one possible saving. Pin the conversation from its sidebar menu. Reopen it, then reopen the sheet and confirm the number. A pin helps you find the chat again. It does not refresh the data.

**Receipt log for step 4.** The music provider confirms one debit under M05. The repair shop confirms that P17 was a screen replacement. The market returned 100 under R11. The transfer destinations belong to this household.

## Day 2 | Which trip fits?

Open [02-Family-Trip](02-Family-Trip.xlsx) alongside your corrected dashboard. Three people will travel for two nights. The goal is the lowest confirmed cost within the available amount. If plans may change, consider cancellation terms separately.

1. Copy your checked budget from Dashboard C8 into your notes. Calculate both trips on paper. Mark the charges that apply once per person. Circle anything you would ask the provider.
2. In ChatGPT, create a private **Project** called **My AI Assistant**. Open its menu, find Project settings and save the following instructions. If unavailable, save them in Notes and paste them first in each new chat.

```text
Help me make a decision. Use only the sources I select for this task.
First identify each file and quote the relevant row or cell.
Separate facts, calculations and missing information. Never assume a blank is zero.
Show the arithmetic. Give a recommendation and what could change it.
Ask me before editing a file, sending anything or making a booking.
```

3. Start a **new chat inside the Project**. Select both files again with the file picker, Drive tool, supported @ mention or links. Ask for the current budget and both booking fees before asking for a recommendation. Check those figures. If only one file is accessible, paste the relevant rows from the other.

```text
Compare River and Hills for three people using 01-Spending and 02-Family-Trip.
Give the group total, amount left and cancellation terms for each.
Which would you choose and what would you ask before paying?
```

4. Save the first quote. The provider revises the River booking fee to **1,500 THB total**. Replace Offers C11. Predict the effect. Start another chat in the Project, select the files again and ask it to read C11 without telling it the new number. If it gives the old value, use the fallback above. Check C12 and D12 by hand.
5. Save your choice, two supporting figures and a question about cancellation. Tell someone what changed without looking at the chat.

## Day 3 | Should the shop repeat the promotion?

Open [03-Shop](03-Shop.xlsx). Compare two seven-day periods. Week 2 had a promotion. Your job is to advise the owner.

1. Start with paper. What increased? Which amounts can you calculate now? Name the evidence you still need.
2. Start a new chat with your saved instructions. Select only the shop report. Ask for a comparison after listed costs. Identify the rows supporting each claim. Keep unknown values visible.
3. Ask the instructor for the outstanding document once you have explained the gap. Enter the documented amount in the matching cell, predict the effect and check the revised comparison. If studying alone, test an explicitly hypothetical cost and label the conclusion conditional.
4. Give a one-minute briefing. State your recommendation, show two source figures, name one uncertainty and say what would change your mind. Explain whether the comparison proves what caused the result.
5. Save the instructions without any sample data. Name one personal task where you could reuse them next week.

[Phone examples](../phone.md) · [Workshop agenda](../README.md) · [Google Drive in ChatGPT](https://help.openai.com/en/articles/10929079-google-drive-app-and-setup-in-chatgpt) · [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
