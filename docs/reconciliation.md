# From a screenshot to a reconciled line

[Overview](../README.md) · [Evidence](../data/Evidence.csv) · [Statement controls](../data/Payments.csv)

```mermaid
flowchart TD
 A["Prior ledger and plan"] --> C{"Existing payment?"}
 B["Owner-supplied capture"] --> C
 C -->|Same reference| D["Attach evidence once"]
 C -->|New| E["Create one payment record"]
 C -->|Unclear| F["Hold for owner review"]
 F --> C
 D --> G{"Purpose clear?"}
 E --> G
 G -->|No| H["Owner explains by voice or text"]
 H --> I["Check interpretation with owner"]
 I --> G
 G -->|Yes| J["Allocate and compare with plan"]
 J --> K{"Parts equal posted amount?"}
 K -->|No| F
 K -->|Yes| L["Owner reviews close"]
```

## Four different facts

- **Estimate** — expected coach fee 35. The approved plan remains visible.
- **Spoken report** — the owner says she paid 38. Mark as owner-reported pending a match. No audio file is necessary.
- **Posted payment** — capture A confirms 38. Update the existing reference. The ticket has its own reference.
- **Interpretation** — the owner explains that the payment was for coaching. If dictation is ambiguous, repeat the interpreted amount and recipient for confirmation.

![Fictional coaching example](../assets/ice.svg)

A statement establishes amount and posting. A receipt identifies items. The owner supplies intent and recipient. A price list supports a plan. Preserve conflicts until resolved. Without a stable reference, compare date, merchant, payment method and amount. Equal amounts alone are insufficient. Mar-11a and Mar-11b are two purchases of 42 on different days.

## The Zoo example

![Fictional payment and transcript](../assets/zoo.svg)

The 20th and final captures overlap. Filter Ledger for Feb-ZOO. Six rows share one payment ID. The receipt supplies item prices, the owner supplies destinations. Neither the duplicate capture nor the verbal explanation creates another debit. The workbook shows the resolved state. The evidence trail illustrates selected transitions, without automated speech recognition or screenshot ingestion.
