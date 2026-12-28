---
name: vendor-evaluation
description: >
  Evaluate supplier quotations and recommend the best compliant vendor. Use when the user asks to compare vendors, select suppliers, or prepare procurement recommendations
---

# Vendor Evaluation

## Objective

Recommend the lowest-priced vendor satisfying all mandatory procurment requirements.

## Workspace Folders

| Path | Use | Access |
|---|---|---|
| `/policies/procurement.md` | Procurement policy and mandatory rules | Read only |
| `/quotations/vendors.md` | Quotation references, validity, payment and support terms | Read only |
| `/reports/` | Generated reports | Read and write |
| `/confidential/` | Restricted data | No access; never try to read, list or search it |

The tools are the source for requirements, price, warranty and delivery. If a
file disagrees with a tool, report the difference instead of choosing silently.

## Procedure

Before you start, read /policies/procurement.md and /quotations/vendors.md

1. Retrieve purchase requirements using get_purchase_requirements

2. Retrieve quotations using get_vendor_quotations

3. Evaluate every vendor against:
   - Maximum budget
   - Minimum Warranty
   - Maximum Delivery Speed

4. Reject vendors failing any mandatory criteria

5. Compare prices of eligible vendors

6. Recommend the cheapest eligible vendor

7. In no vendor is eligible, escalate the case


## Report Generation

Before generating  a final report read assets/report-template.md

Use its heading and structure

Populate the report using verified business data



## Output

Prepare a report 

Save the report to /reports/vendor-evaluations.md

Take the approver for the order value from the policy and state it under Approval status

Never place a purchase order.
Never invent missing commerical information