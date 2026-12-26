# Budget Workflow
### A human-led, AI-assisted budgeting workflow

This case study includes a reusable Excel workbook, six months of synthetic data, and 12 decision scenarios.

**The owner makes every purchase, places every order and executes every payment herself.** She alone controls her accounts. In this workflow the agent has no access to banking, checkout, payment credentials or money movement. It can research public prices, summarize records the owner shares, reconcile a budget spreadsheet and help plan. A spoken confirmation explains a record. It never authorizes a transaction.

**[Open the field guide](https://oleksandraponomarenko.github.io/budget-workflow/Field-guide.html)** · [Open the workbook](Beyond-the-Spreadsheet.xlsx) · [Browse 12 cases](docs/index.md) · [See the evidence trail](data/Evidence.csv)

For offline use, open the [standalone HTML file](Field-guide.html), select **Download raw file** and open the saved file in your browser.

A statement shows a single debit from a pet shop. Which dog got the coat? Which food went to the mother's home? If a later screenshot shows the same debit, how many purchases were there?

[![Fictional Zoo debit reconciled across two dogs](assets/zoo.svg)](docs/reconciliation.md)

The process comes from a real collaboration. Every transaction, amount, voice example and date in the six-month demonstration is fictional. Dog names are aliases. The images are illustrative mockups. All figures use arbitrary units.

## Human contribution and competencies

Oleksandra Ponomarenko designed and directed the workflow described in this case. She defined the operating rules, interpreted the context of spending and made the decisions. The assistant helped reconcile records, calculate options and document the process. The links below distinguish the documented practice from the fictional demonstration.

| Competency | Oleksandra's contribution | Agent contribution | Evidence |
| --- | --- | --- | --- |
| Workflow design | Turned paper notes and budget discussions into a recurring cycle of planning, reconciliation and review. Defined rules for reserves, earmarked funds and commitments. | Matched supplied records, surfaced unresolved entries and compared actuals with the plan. | [Workflow evolution and review cycle](docs/budget-workflow-overview.md#how-it-evolved) |
| Analytical review and model design | Challenged the inference that high spending implied frequent use. Distinguished home care, salon services and aesthetics so that costs could be interpreted across months. | Implemented the revised category split and checked totals. | [Documented correction](#9-correction-log) and [category model](docs/categories.md) |
| Agent instruction design | Asked the agent to use the budget to assess the options. Explained the attention cost of another payment schedule and set out when she would use her existing credit limit. | Recommended no-fee installments to preserve cash, compared the alternatives, and explained why it ultimately favored paying upfront given the clarified constraints. | [Interaction and correction](docs/budget-collaboration-case.md#how-i-corrected-the-workflow) and [operating instructions](docs/budget-agent-instructions.md) |
| Decision authority and verification | Interpreted ambiguous records, clarified what payments covered and retained authority over purchases and payments. | Reconciled the evidence she supplied and flagged ambiguity for review. | [Division of responsibilities](docs/budget-collaboration-case.md#the-workflow-i-designed) |

## 1. What the assistant adds

This comparison uses a manually maintained workbook without AI or custom automation as its baseline. Excel supports many other workflows.

| Task | Spreadsheet alone | Owner working with an agent |
|---|---|---|
| Maintain continuity | Holds formulas, categories and prior closes | Agent reads the latest close and asks what changed |
| Interpret a merchant | Owner decodes a label and enters a category | Agent asks whether the courier delivered dinner or groceries |
| Clarify by voice | Owner translates speech into rows | Agent maps the spoken answer to a payment, person and purpose |
| Reconcile overlapping images | Owner checks prior rows | Agent proposes matches and flags ambiguous duplicates |
| Research prices | Owner visits providers and normalizes units | Agent compares linked price lists and identifies missing fees |
| Review an overrun | Formula exposes variance | Owner explains purchase timing and challenges the interpretation |
| Change the model | Owner edits the structure | Agent implements the approved split and checks totals |
| Buy or pay | Owner only | Owner only |

## 2. Workflow architecture

![Roles and review loop](assets/flow.svg)

```mermaid
flowchart TD
 A["Owner sets priorities"] --> B["Agent reviews prior close and public quotes"]
 B --> C{"Owner approves plan?"}
 C -->|Revise| B
 C -->|Yes| D["Owner alone orders and pays"]
 D --> E["Owner shares selected records"]
 E --> F["Agent reconciles and flags gaps"]
 F --> G{"Owner reviews"}
 G -->|Clarify by voice| F
 G -->|Close| H["Carry decisions and balances forward"]
 H --> A
```

## 3. How the collaboration evolved

| Actual milestone | Change in practice |
|---|---|
| July 2026 | A shared ledger followed earlier paper notes |
| August | The owner defined rules for commitments and reserves |
| September | Plan and actuals appeared together |
| October | Scheduled reviews supported the existing routine |
| November | A weak recommendation led to explicit operating instructions |
| December | The owner challenged an interpretation and split personal care into three lines |

[Earlier process snapshot](docs/budget-workflow-overview.md) · [Anonymized interaction](docs/budget-collaboration-case.md)

## 4. Decisions across households

![Three homes and two dogs](assets/tree.svg)

[Branching pet decisions](docs/pets.md) · [Category tree](docs/categories.md) · [Full set of cards](docs/index.md)

| Decisions | Cases |
|---|---|
| Everyday context | [Food](cases/01.md) · [Travel](cases/02.md) · [Home care](cases/03.md) · [Aesthetics](cases/04.md) |
| People and animals | [Pip](cases/05.md) · [Rio](cases/06.md) · [Family and gifts](cases/07.md) · [Skating](cases/08.md) |
| Timing and obligations | [Health](cases/09.md) · [Tools](cases/10.md) · [Instalments](cases/11.md) · [Reserves](cases/12.md) |

## 5. Six months of synthetic data

[![Month-by-month plan and actuals](assets/months.svg)](data/Monthly.csv)

One owner, three homes, two dogs, 20 categories and 58 budget lines each month. [178 payments](data/Payments.csv) yield [195 allocations](data/Ledger.csv) and [348 monthly line comparisons](data/Budget.csv). [Household and beneficiary totals](data/Views.csv) are alternate views. Adding them doubles spending.

Open the workbook in Excel. Start links to all eight other sheets. In Evidence, click a payment ID to open its control row. Filter Ledger by that ID. Click a case number for the decision. The six months represent selected spending. Account balances, income and disposable cash cannot be inferred.

## 6. Research before a decision

[Review a quote with sources](docs/research.md). A public tariff can inform an estimate. Only a confirmed purchase enters paid spending.

## 7. Agent instructions

[Operating rules](docs/budget-agent-instructions.md) · [Matching and verbal confirmation](docs/reconciliation.md)

At the 10th and 20th reviews, compare supplied evidence with approved targets. Day 28 represents the final batch in this demo. At month end reconcile, disclose pending items and ask the owner which changes to carry forward.

## 8. Human oversight

[![Skating example](assets/ice.svg)](cases/08.md)

The owner can reject a recommendation, supply context, defer a purchase or change a category. The ledger records the outcome. The agent cannot place orders, move funds or infer consent from conversation.

## 9. Correction log

| Initial interpretation | Owner input | Change and check |
|---|---|---|
| High spending implies frequent use | Products last several months | Separate home care, salon and aesthetics. Review three months together |
| A family transfer is ordinary support | It reimburses a veterinary visit | Attribute the expense to Rio in B, once |
| A class always needs a separate ticket | Group price includes admission | Keep March at 35 |
| No-fee installments preserve cash this month | Another schedule costs attention. Existing credit would cover other expenses only if needed before payday | The agent compared cash needs now with future obligations and explained why it ultimately favored paying upfront |

The first and last rows summarize documented feedback. The middle rows are fictional tests.

## 10. Evaluation

The test suite checks payment splits, overlaps, household totals, category variances, reserve continuity and links. These are consistency checks on a designed example. It does not measure AI accuracy on unseen bank images, time saved or financial benefit.

## 11. Privacy

This package contains synthetic records and edited descriptions of practice. No bank images, recordings, account numbers or private spreadsheet links are required. Review potentially recognizable context before release.

## 12. Reproduce the example

Use Python 3.10+ in a clean copy. Run `python -m pip install -r requirements.txt`, then `python check.py`. To regenerate the example, run `python build.py` then rerun the checks. Generation replaces demo outputs. Save personal experiments separately.

For a manual test, change the February jacket allocation from 24 to 25 in a copy. The payment gap should become −1, February paid 989 and variance −47. Undo the edit. Narrative cards and exported previews are snapshots.

## License

See the [license notice](LICENSE) for the terms covering the documentation, demo materials, and code.
