# Beyond expense tracking: Designing an AI-assisted budgeting workflow

*An anonymized portfolio case based on a real interaction. Names, dates, amounts, providers, and identifying purchase details have been removed. Dialogue is paraphrased. The case documents the decision process; the final payment was not confirmed.*

## The workflow I designed

I use an AI agent to help maintain a personal budget and think through decisions that affect it. I provide transaction screenshots and explain entries whose bank labels are ambiguous. The agent reconciles overlapping screenshots and receipts, records confirmed transactions, checks the totals, and models the impact of a new expense.

The spreadsheet is the record we work from. The harder problem is that one person is carrying most of the financial responsibility for spending that affects several people. I wanted an agent that could take on the work of assembling the evidence, challenge my assumptions where warranted, and offer an informed second opinion. I keep the final decision.

## Where the agent fell short

An unplanned veterinary expense created a choice between paying upfront and taking a no-fee installment plan. The agent calculated the installment amounts correctly. But when I leaned toward installments, it endorsed installments; when I suggested paying upfront, it endorsed that too. It then asked me to work out whether I could clear a possible credit-card balance the following month.

That response exposed a workflow defect: the calculations were available, but the agent handed the synthesis back to me. It also initially treated two charges from one provider as insufficient evidence of two distinct subscriptions, instead of recognizing that my count referred to subscriptions rather than provider names. I clarified that the two charges covered separate accounts, and the agent corrected the ledger. The statement was useful evidence of amounts and dates; I was the source for what the payments covered.

## How I corrected the workflow

I explained that an additional installment schedule had a real cost in attention: I was already managing several payment schedules. I also clarified that I use an existing credit line as a temporary bridge between paydays and normally clear the balance in full within the grace period. That changed the scenario the agent needed to assess.

| Option | What it preserves | What it costs or depends on |
|---|---|---|
| Pay upfront | No new account or installment schedule | Less cash available immediately; any card balance needs to be cleared by the applicable deadline |
| Use no-fee installments | More cash available this month and a known payment schedule | Another recurring obligation to track alongside existing payments |

The agent could calculate the difference in cash needed this month and the future payments without knowing my exact salary. It could not calculate my actual remaining cash from an expense plan or infer my salary from account top-ups. Those were limits to state, not reasons to stop the analysis.

Once the existing grace-period practice was clear, the agent explained why it leaned toward upfront payment under the revised scenario. The recommendation changed because the financing alternative changed, not because I had expressed a different preference.

## What this case demonstrates

I turned the failure into concrete operating rules: reconcile the full batch, use the right source for each fact, separate spending plans from cash and debt, and explain what would change a recommendation. The companion [agent instructions](budget-agent-instructions.md) make these rules reusable.

My quality check is practical: can the agent show its work, give an independent view, and make it easier to decide without asking me to reconstruct the budget? It should also recognize why an expense matters and be able to move naturally between a human conversation and precise arithmetic. This case records an observed correction and a workflow revision; it does not claim measured savings or a final payment outcome.

