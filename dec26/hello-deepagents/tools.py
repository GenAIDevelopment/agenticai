from langchain.tools import tool

@tool
def get_vendor_quotations() -> list[dict]:
    """Retrieve laptop purchase quotations from approved vendors.

    Returns:
        list[dict]: Vendor quotations with price, warranty and delivery.
    """
    return [
        {
            "vendor": "Vendor A",
            "total_price": 550000,
            "warranty_years": 3,
            "delivery_days": 7,
        },
        {
            "vendor": "Vendor B",
            "total_price": 510000,
            "warranty_years": 1,
            "delivery_days": 14,
        },
        {
            "vendor": "Vendor C",
            "total_price": 580000,
            "warranty_years": 3,
            "delivery_days": 5,
        },
    ]




@tool
def get_purchase_requirements() -> dict:
    """Retrieve the organization's laptop purchase requirements.

    Returns:
        dict: Quantity, budget, warranty, delivery and selection policy.
    """
    return {
        "quantity": 10,
        "maximum_budget": 600000,
        "minimum_warranty_years": 3,
        "maximum_delivery_days": 10,
        "selection_policy": "Lowest price compliant vendor",
    }