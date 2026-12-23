# Twenty categories and 58 budget lines

[Overview](../README.md) · [All plans](../data/Budget.csv)

Each line ID has its own target. Delivery is also a channel. A courier can carry groceries or a prepared meal.

```mermaid
flowchart TD
 R["Owner budget"] --> G0["Food"]
 G0 --- B0x0["L01 Market groceries · L02 Delivered groceries"]
 G0 --- B0x2["L03 Prepared meal · L04 Delivery fee"]
 G0 --- B0x4["L05 Tip · L06 Coffee"]
 G0 --- B0x6["L07 Restaurant"]
 R["Owner budget"] --> G1["Transport"]
 G1 --- B1x0["L08 Commute taxi · L09 Vet taxi / Pip"]
 G1 --- B1x2["L10 Transit pass"]
 R["Owner budget"] --> G2["Home care"]
 G2 --- B2x0["L11 Cream · L12 Hair colour"]
 G2 --- B2x2["L13 Hygiene"]
 R["Owner budget"] --> G3["Salon"]
 G3 --- B3x0["L14 Manicure · L15 Pedicure"]
 G3 --- B3x2["L16 Haircut"]
```

```mermaid
flowchart TD
 R["Owner budget"] --> G4["Aesthetics"]
 G4 --- B4x0["L17 Clinic visit"]
 R["Owner budget"] --> G5["Pets"]
 G5 --- B5x0["L18 Food / Pip · L19 Prevention / Pip"]
 G5 --- B5x2["L20 Toys / Pip · L21 Maltese grooming / Pip"]
 G5 --- B5x4["L22 Eye follow-up / Pip · L23 Vet exam / Pip"]
 G5 --- B5x6["L24 Travel carrier / Pip · L25 Food / Rio"]
 G5 --- B5x8["L26 Prevention / Rio · L27 Toys / Rio"]
 G5 --- B5x10["L28 Boxer vet visit / Rio · L29 Nail care / Rio"]
 G5 --- B5x12["L30 Bedding / Rio · L56 Winter jacket / Pip"]
 G5 --- B5x14["L57 Treats / Pip · L58 Treats / Rio"]
 R["Owner budget"] --> G6["Family"]
 G6 --- B6x0["L31 Parent support / Parent · L32 Study allowance / Adult child"]
 R["Owner budget"] --> G7["Gifts"]
 G7 --- B7x0["L33 Birthday gift / Adult child · L34 Holiday parcel / Parent"]
```

```mermaid
flowchart TD
 R["Owner budget"] --> G8["Skating"]
 G8 --- B8x0["L35 Rink entry · L36 Private coach"]
 G8 --- B8x2["L37 Group incl ice · L38 Blade sharpening"]
 R["Owner budget"] --> G9["Health"]
 G9 --- B9x0["L39 Quarterly supply · L40 Check-up"]
 G9 --- B9x2["L41 Dental care"]
 R["Owner budget"] --> G10["Work tools"]
 G10 --- B10x0["L42 Design software · L43 AI workspace"]
 R["Owner budget"] --> G11["Leisure"]
 G11 --- B11x0["L44 Streaming · L45 Books"]
```

```mermaid
flowchart TD
 R["Owner budget"] --> G12["Education"]
 G12 --- B12x0["L46 Course"]
 R["Owner budget"] --> G13["Writing"]
 G13 --- B13x0["L47 Editorial review"]
 R["Owner budget"] --> G14["Instalments"]
 G14 --- B14x0["L48 Device payment"]
 R["Owner budget"] --> G15["Household"]
 G15 --- B15x0["L49 Repair · L50 Supplies"]
```

```mermaid
flowchart TD
 R["Owner budget"] --> G16["Utilities"]
 G16 --- B16x0["L51 Energy · L52 Internet"]
 R["Owner budget"] --> G17["Legal"]
 G17 --- B17x0["L53 Document fees"]
 R["Owner budget"] --> G18["Clothing"]
 G18 --- B18x0["L54 Shoes"]
 R["Owner budget"] --> G19["Giving"]
 G19 --- B19x0["L55 Donation"]
```

