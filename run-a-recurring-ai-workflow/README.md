# Run and manage a recurring AI workflow

## Intro & Setup

Bring your checked prompt from [Verify an AI sales briefing](../verify-a-sales-briefing/). Open the downloaded `sales-lab.html` and select **Your workflow** to use the prompt builder, or copy the card below into your notes. Start with the same fictional reports.

## Example & Use Cases

Use this card to rehearse a daily briefing. Change the details when you adapt it to your own work.

| Field | Example |
| --- | --- |
| Goal | Check the previous business day's delivery sales before deciding what to follow up on. |
| Approved sources | The GrabFood and LINE MAN reports I paste for that business date. |
| Trigger and timezone | Manually after the reports arrive, using the Asia/Bangkok business date I specify. |
| Expected output | A row per platform with completed orders, gross THB and a source reference. Flag missing reports. Give a combined total only when both reports are present. |
| Destination | This private chat for review. |
| Verification | Open each cited report. Check the reporting date and gross-sales field. Recalculate the total or confirmed subtotal. |
| Actions I handle | Decide whether to follow up and contact the platform myself. |

## How to Do It

1. Save your card and build a prompt from it. Run it in a fresh chat with the two 8 December reports. Verify two facts and then rehearse with a missing report. Refine the prompt if it guesses or adds incompatible values.
2. For the independent run, start another fresh chat. Use only the report the instructor hands you, specify its business date, and check whether your card produces the correct figures and missing-source flag. Name a task of your own and say which source, output, and review step you would use.
3. Inspect the assistant's connected apps or integrations. If one is connected, check the read and write permissions shown by the service and locate where to disconnect or revoke it. For a paste-only run, show which messages you supplied and explain which actions you handled yourself. Prompt instructions guide the assistant. The service's permission settings control its access.
4. If you choose to schedule a version, use an approved test source and review destination. Observe a scheduled run, check its output, and demonstrate how to pause it. You can complete the workshop with a manual workflow you can repeat yourself.

**125%** Add an exception condition such as reporting only when a source is missing after a cutoff. Test it on both sides of the cutoff.

**150%** Create a second test run with delayed or inconsistent input. Show what reaches you and how you would handle a failed or repeated notification.

## FAQ

**Do I need to connect my email?** You can use a document, a public source, or a manual input when that fits the task. Connect accounts only when the access is useful and you understand what it grants.

**How do I know the schedule works?** See a run happen and verify its result in the intended destination. A manually generated preview verifies the prompt.
