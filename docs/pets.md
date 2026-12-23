# Two dogs, two homes, one payer

[Overview](../README.md) · [Options](../data/Options.csv) · [Pip](../cases/05.md) · [Rio](../cases/06.md)

```mermaid
flowchart TD
 O["Owner pays"] --> A["Home A"]
 O --> B["Mother • Home B"]
 A --> P["Pip • Maltese"]
 B --> R["Rio • Boxer"]
 B --> M["Support and gifts"]
 P --> P1["Food, treats, toys and coat"]
 P --> P2["Grooming and eye follow-up"]
 P --> P3{"Clinical expense?"}
 P3 -->|Exam paid| E["Record exam and tag taxi"]
 P3 -->|Possible tests| T["Keep quote conditional"]
 P3 -->|Deferred| D["Keep separate reserve target"]
 R --> R1["Food, treats and bedding"]
 R --> R2["Prevention and nail care"]
 R --> R3{"Vet bill?"}
 R3 -->|Reimbursed| V["Allocate to Rio in B"]
 R3 -->|Possible follow-up| U["Request quote"]
```

These are alternative planning branches. There is no evidence for numerical probabilities. Clinical decisions belong to the owner and veterinarian. Only the owner pays. For a reimbursement, the underlying bill explains the transfer and adds no second owner expense.

March example: Pip’s exam is 28 in Pets. The 12-unit ride remains in Transport with Pip as beneficiary. The visit costs 40 across categories. Ordinary support for the mother remains separate.
