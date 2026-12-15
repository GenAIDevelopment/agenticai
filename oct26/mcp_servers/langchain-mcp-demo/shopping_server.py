
from mcp.server import MCPServer

mcp = MCPServer("Shopping")

products = {
    "laptop": {"price": 66000, "stock": 10},
    "keyboard": {"price": 1500, "stock": 25},
    "mouse": {"price": 800, "stock": 40}
}


@mcp.tool()
def search_products(query: str) -> list[dict]:
    """Search for products matching a search query.

    Searches product names using case-insensitive partial matching.

    Args:
        query: Product name or keyword to search for.

    Returns:
        list[dict]: Matching products with their names, prices,
            and available stock.

    Example:
        search_products("key") ->
            [{"product": "keyboard", "price": 1500, "stock": 25}]
    """
    query = query.strip().lower()

    if not query:
        return []

    results = []

    for name, details in products.items():
        if query in name.lower():
            results.append({
                "product": name,
                "price": details["price"],
                "stock": details["stock"]
            })

    return results


@mcp.tool()
def get_price(product: str) -> float:
    """Get the price of a product.

    Args:
        product: Name of the product.

    Returns:
        float: Price of the product in rupees.

    Raises:
        ValueError: If the product does not exist.

    Example:
        get_price("laptop") -> 66000.0
    """
    product = product.strip().lower()

    if product not in products:
        raise ValueError(f"Product '{product}' not found.")

    return float(products[product]["price"])


@mcp.tool()
def check_stock(product: str) -> int:
    """Check the available stock of a product.

    Args:
        product: Name of the product.

    Returns:
        int: Available quantity of the product.

    Raises:
        ValueError: If the product does not exist.

    Example:
        check_stock("keyboard") -> 25
    """
    product = product.strip().lower()

    if product not in products:
        raise ValueError(f"Product '{product}' not found.")

    return products[product]["stock"]


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=18001,
        json_response=True
    )
