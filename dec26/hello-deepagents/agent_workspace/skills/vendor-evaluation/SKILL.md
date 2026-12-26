---
name: vendor-evaluation
description: >
  Evaluate supplier quotations and recommend the best compliant vendor. Use when the user asks to compare vendors, select suppliers, or prepare procurement recommendations
---

# Vendor Evaluation

## Objective

Recommend the lowest-priced vendor satisfying all mandatory procurment requirements.

## Procedure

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

Save the report to /vendor-evaluations.md

Never place a purchase order.
Never invent missing commerical information