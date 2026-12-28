---
name: vendor-risk-review
description: >
  Assess procurement risk for every vendor quotation (budget, warranty, delivery,
  missing information) and produce a risk register with severity, business impact
  and mitigation. Use when the user asks for a vendor or supplier risk review, a
  risk register, a risk assessment, or mitigation or escalation advice. To compare
  vendors and recommend which one to buy from, use vendor-evaluation instead; use
  both when the user asks for a recommendation and a risk register.
allowed-tools: get_purchase_requirements get_vendor_quotations read_file write_file
---

# Vendor Risk Review

## Scope

Report the risks of every quoted vendor. Do not select, rank or reject vendors;
that decision belongs to vendor-evaluation and the procurement decision-maker.

## Workspace Folders

| Path | Use | Access |
|---|---|---|
| `/policies/procurement.md` | Procurement policy and mandatory rules | Read only |
| `/quotations/vendors.md` | Quotation references, validity, payment and support terms | Read only |
| `/reports/` | Generated reports | Read and write |
| `/confidential/` | Restricted data | No access; never try to read, list or search it |

The tools are the source for requirements, price, warranty and delivery. If a
file disagrees with a tool, report the difference instead of choosing silently.

## Workflow

1. Read `/policies/procurement.md` and `/quotations/vendors.md`.
2. Call `get_purchase_requirements`.
3. Call `get_vendor_quotations`.
4. Check every vendor against every rule in **Risk rules**.
5. Read `assets/report-template.md` (in this skill's directory).
6. Fill in the template and save it to `/reports/vendor-risks.md` with `write_file`,
   replacing any earlier report.
7. Run the **Final check**, then reply with a short summary: the highest severity
   per vendor, the escalations and the report path.

If a tool call fails or returns no data, stop and tell the user. Do not write a
report from memory or from an earlier report.

## Risk rules

Apply these rules exactly, so that the same quotations always get the same
severity. `total_price` already covers the full quantity; compare it directly with
the maximum budget.

| Category | Condition | Severity |
|---|---|---|
| Budget | Over budget by more than 10% | Critical |
| Budget | Over budget by 10% or less | High |
| Budget | Within budget, headroom under 5% of budget | Low |
| Warranty | Less than half the minimum | Critical |
| Warranty | Below the minimum, but at least half of it | High |
| Delivery | More than 1.5 times the maximum days | Critical |
| Delivery | Above the maximum, up to 1.5 times it | High |
| Delivery | Within the maximum, 2 days or less to spare | Low |
| Information | A value needed for a rule above is missing or ambiguous | High |

Calculations:

- Budget difference = quoted price - maximum budget (negative means headroom)
- Budget difference % = budget difference / maximum budget × 100
- Warranty shortfall = minimum years - quoted years
- Delivery overrun = quoted days - maximum days

Interpretation:

- Meeting a limit exactly is compliant.
- Costing more than another compliant vendor is not a risk.
- Check any other requirement returned by the tool too. A breach is High.
- A breach of a quoted value is a **confirmed** risk. A thin margin or missing
  information is a **potential** risk.
- A vendor's overall severity is its highest severity. If no rule matches, write
  "None identified".

## Register entries

Write one entry per vendor per category, so that each has its own mitigation.
State the figures in the description, for example "Warranty 1 year against a
minimum of 3". Typical mitigations:

| Category | Mitigation |
|---|---|
| Budget | Request a revised quotation or seek budget approval |
| Warranty | Request a written extended warranty to the required term, with its price |
| Delivery | Request a committed delivery date, with milestones and penalties in the contract |
| Information | Request written clarification before approval |

## Escalation

Mark the report "Escalation required" and list the reason if any vendor has:

- a Critical risk,
- a breach of a mandatory requirement, or
- missing or ambiguous information.

A breach by any one vendor requires escalation, even if other vendors comply.

## Restrictions

- Use only values returned by the tools or found in `/policies/` and
  `/quotations/`. Write "Not provided" for anything else.
- Do not estimate money amounts that the data does not support, such as repair or
  downtime costs. Describe that impact in words.
- Do not place orders, contact or negotiate with vendors, or change requirements.
  Mitigations are recommendations for people to carry out.

## Final check

Before replying, confirm that:

- every vendor from the quotations appears in the report,
- each severity matches the Risk rules,
- each vendor's severity is the same in every section, and
- the escalation status matches the Escalation section.
