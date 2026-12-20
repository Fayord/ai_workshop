# Everyday AI | Build two skills you can reuse

Start with one simple habit. Say what happened, check the draft, save it once and verify it in the place you will use tomorrow. Practice with fictional records. Keep the files restricted and review permissions on your own device.

## Day 1 | Log one lunch

[Follow the six setup steps](log.md) with a copy of [My Log](My-Log.xlsx). Save your wallet names and instructions. Finish with one L01 lunch for 120 THB in Cash. Ask to log L01 again in a new chat. Check the original to make sure it appears once.

**Keep three things separate.** Your profile describes your preferences. The saved rules tell the assistant what to do. The sheet or your own note holds the receipts. A pinned conversation is a shortcut back to chat.

## Day 2 | Can you trust the logger tomorrow?

Use the same log. Substitute your wallet nicknames for Cash and Card. If joining today, complete the first lunch entry in the [setup guide](log.md). If you already have more examples, use a clean copy with L01 only for this exercise.

1. **Recover.** Close yesterday’s chat. Open your saved skill, Project, Gem or note. Select the original file. Repeat the two B3 reads and optional blank B4 write test in the setup guide before permitting edits. If access fails, paste current fictional rows and save approved entries yourself. In Notes, use one line per receipt and calculate totals by hand.
2. **Try to break it.** Submit L01 again. Search column A first. Repeat with L01 for 125 instead of 120. A reused ID with a changed amount needs review. Keep the original. If chat claims a save you cannot see, refresh the sheet and look up the ID. Pause until the outcome is clear.
3. **Improve the rule.** Give the assistant a bus ride without a wallet. It should ask before drafting. If it guesses or repeats a receipt, edit your saved instructions. Retest the same case.

```text
Ask for missing fields.
Look up the ID first.
If it exists, stop and
show the earlier row.
Wait for my approval.
After saving, check the
ID, amount and total.
If uncertain, stop.
```

4. **Add three records.** Use the date 2026-11-01. Predict the change to net spending and receipt count before each. Check the seven fields and save each approved row once. Enter the row yourself only when no write was attempted or a failed write has been confirmed.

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

```text
Log R04, 2026-11-01.
Lunch refund 20 THB.
Cash, Refund, Food.
```

5. **Verify the totals.** Set Setup B7 to Cash. Read B6 for total spending, B8 for this wallet and B9 for receipt count. Compute the same figures manually. Why does moving money between your wallets change the row count? Switch B7 to Card. Predict which numbers should stay fixed.
6. **Build a formula.** Select blank Setup B17 and enter edit mode before pasting this formula. Use semicolons in place of commas if your locale requires them. Which column selects the wallet? Change B7 back to Cash. Explain why purchases in B17 can exceed net spending in B8.

```text
=SUMIFS(
Log!G2:G501,
Log!D2:D501,B7,
Log!E2:E501,"Expense")
```

**Show someone.** Reopen your updated rules. Try a different receipt ID with the same date, item, wallet and amount as lunch. Ask what evidence would distinguish another real purchase from a duplicate. Keep this as a draft. Answer your weekly question for the week starting 2026-11-01 and cite the rows. Pick one recurring task you would like to simplify tomorrow.

## Day 3 | Teach a new skill

[Build a skill for your own task](second-skill.md). Start with a separate set of instructions. Keep the habit of checking evidence and asking about missing information.

[Phone guide](../phone.md) · [Back to the workshop](../README.md)
