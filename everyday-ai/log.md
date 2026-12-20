# Day 1 | Say it once, keep the receipt

Imagine leaving lunch. You say “Log lunch, 120 baht, Cash.” Your assistant asks for any missing details, shows one row and waits. Tomorrow you can check the total even if you switch assistants.

**Six steps.** Keep your place in Notes. By step 5 you’ll have a saved receipt. Step 6 proves you can do it again. Use fictional data throughout.

## 1 of 6 · Open your own log

Download [My-Log.xlsx](My-Log.xlsx) with **Download raw file**. In Drive upload it, open with Google Sheets and choose **File → Save as Google Sheets**. Name your restricted copy **My Log**. Open **Setup**. The blank **Log** tab will hold your receipts. Keep the November budget file separate.

**Phone** · Use an instructor-prepared copy or open the download in the Sheets app. If you only have chat, use Notes as your temporary log and a calculator. Skip to step 3 after three minutes of setup trouble. Mark Sheets as untested.

## 2 of 6 · Can this assistant reach this sheet?

Choose **one** route. Keep permission screens to yourself. Skip any permissions you don’t want. Never make your sheet public.

- **ChatGPT** · Look under Settings → Apps or Plugins for [Google Drive](https://help.openai.com/en/articles/20001052-using-library-to-manage-files-in-chatgpt). Select My Log in chat if available. On a computer, a separate [ChatGPT add-on in Sheets](https://help.openai.com/en/articles/20001063-chatgpt-for-excel-and-google-sheets) offers limited Free use. If already installed, open it from Extensions and sign in. You can skip installation.
- **Claude** · In chat try + → Connectors → [Google Sheets](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) and select your file or paste its restricted link. Google Drive search and Sheets editing are separate.
- **Gemini** · On an eligible personal account, try Task with [Google Workspace in Gemini](https://support.google.com/gemini/answer/17094507?hl=en) with the file selected. On an eligible computer account, you can also open [Gemini inside the sheet](https://support.google.com/docs/answer/14356410?hl=en).

**Read.** Type a made-up word and two digits in Setup B3. Keep them out of chat. Ask this, change B3 yourself and ask again.

```text
Read Setup B3 in My Log.
Give the file name, tab
and exact current value.
If unavailable, say so.
Make no edits.
```

**Write.** Only if both values match and you want edits, check B4 is blank. Ask the following and review any permission request. Refresh the original in Sheets, check B4 and clear the test mark yourself.

```text
In My Log, put TEST in
Setup B4 only if blank.
Change nothing else.
If you cannot edit,
say so and stop.
```

Record your route. **Write** means you saw TEST in the original. **Read** means both reads worked and you will enter the rows yourself. **Manual** covers stale data, file uploads, skipped access and pasted snapshots. After one retry, continue manually. Repeat these checks when changing chats, tools or accounts before allowing writes.

## 3 of 6 · Let the assistant interview you

While your instructor is away, copy this once. Answer one question at a time. Use nicknames such as Cash and Card. Skip real balances and account numbers.

```text
Help me design my THB
expense logger. Ask one
question at a time.
Wait for each reply.
1. How many wallets do I
use? What nicknames?
2. Which do I use most?
3. Which categories
matter? Give examples.
4. How do I describe a
transfer or a refund?
5. What question do I
want answered weekly?
Summarize my answers as
a short reusable profile.
No transactions or edits.
```

Check that the profile sounds like you. Type your favorite wallet in Setup B7, your list of wallets in B11, categories in B12 and question in B13. Save the full profile in Notes. Choose an example you want the assistant to ask about instead of guessing.

## 4 of 6 · Save your own Log skill

**Fast route for any phone or laptop.** Put your profile and the following rules together in a note called **My Log**. Paste both into a fresh chat. You can dictate receipts after that. Keep the private file link in a separate bookmark.

```text
When I say Log, preview
one tab-separated row.
Use this column order.
ID, date YYYY-MM-DD,
item, wallet, type,
category, positive THB.
Ask for missing details.
Expense adds to spending.
Refund subtracts.
Transfer between my own
wallets adds zero. Use
the source wallet.
Predict the change.
Check IDs in My Log.
Stop on repeats or ask
me to check if offline.
Wait for my approval.
Default to draft only.
Only if I request and
verify live editing now,
recheck ID and append
once to the next empty
Log row A:G, rows 2-501.
Never replace data.
Check the Log row and
Setup B6 and B9.
If unsure, stop. Never
retry a write blindly.
```

**Want to call it by name?** Pick one if available. Save the rules and profile without any receipts. A saved instruction carries the method. Access to a file must still be checked.

- **ChatGPT** · Use [a private Project](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) → Project settings → instructions. Start your next chat there. If [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) appears under Plugins, choose Add → Create with chat and ask it to make an **expense-log** skill from your rules. Review before installing.
- **Claude** · Review the [plain-text skill](expense-log/SKILL.md). To personalize it, add your profile below the heading in a local copy. Zip the expense-log folder with SKILL.md inside, or download our [starter ZIP](expense-log.zip) and keep the profile in Setup and Notes. In [Plugins](https://support.claude.com/en/articles/12512180-use-skills-in-claude), choose Add → Upload plugin if available. Enable the skill and ask to use **expense-log**. If uploads or code execution are unavailable, stay with Notes.
- **Gemini** · On the [Gemini website](https://support.google.com/gemini/answer/15146780?hl=en), try Settings → Gems → New Gem. Name it **My Log**, paste the rules and profile into Instructions, then Save. Open the saved Gem when logging.

## 5 of 6 · Save one real row in your practice copy

Substitute your own wallet and category nicknames for Cash and Food. Ask for a preview first.

```text
Log L01, 2026-11-01.
Lunch 120 THB, Cash.
Expense, Food.
Show the draft first.
```

Read the seven fields aloud. Search Log column A for L01. If already there, stop. Predict the change before saving.

- **Write** · After verifying access in this chat, approve that one row in your My Log copy. Open Sheets and check it appeared once. If uncertain, refresh and search for L01 before doing anything else.
- **Read or manual** · Copy the row into Log A2 if blank. If the phone puts everything in one cell, undo and enter the seven fields one at a time. In Notes, keep one line per receipt. Do this only if no write was attempted or you confirmed it failed.

**Check** · On an empty log, Setup B6 should now show 120, B9 should show 1. Set B7 to the wallet you used. Does B8 agree? Tap B6 to inspect the formula. Which column tells it whether to add or subtract?

## 6 of 6 · Come back tomorrow

Close chat. Reopen your skill, Project, Gem or note in a fresh conversation. Select My Log and retest access, or paste the current fictional rows. **Try L01 again first.** Stop if the assistant proposes saving it twice. Check that B9 still shows 1.

Then give these receipts **one at a time**. Use the same approval and verification steps for each. Substitute your nicknames.

```text
Log B02, 2026-11-01.
Bus 80 THB, Card.
Expense, Travel.
```

```text
Log T03, 2026-11-01.
Move 500 THB from Cash
to my own Card wallet.
Transfer, Transfer.
```

Predict B6 and B9. Explain why moving money between your wallets changes only one of these figures. Ask your weekly question for the week beginning 2026-11-01. Point to the receipt IDs behind the answer.

**Try it yourself** · Add a THB 20 lunch refund to Cash with a new ID. Check B6 and B8. For a wallet calculation, set B7 to Cash and inspect B8. Its two SUMIFS formulas filter by wallet and type, then subtract refunds from expenses. To reuse your setup, keep your copy and preferences. Start a clean copy for other data.

**Build one formula** · In blank Setup B17, calculate gross purchases for the wallet named in B7. Enter edit mode in B17 before pasting the formula so it stays in one cell. If your locale uses semicolons, replace the commas. Change B7 and explain the result. After a refund, compare it with B8. Which one answers “How much did I spend after refunds?”

```text
=SUMIFS(
Log!G2:G501,
Log!D2:D501,B7,
Log!E2:E501,"Expense")
```

**Done** · You can reopen the rules, show a saved receipt and explain the total. Now audit someone else’s [November spending](README.md) or use the [grouped phone example](../phone.md). Keep your practice receipts out of the trip budget.
