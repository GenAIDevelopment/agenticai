
from mcp.server import MCPServer

mcp = MCPServer("Calculator")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        float: Sum of a and b.

    Example:
        add(10, 5) -> 15.0
    """
    return a + b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract the second number from the first number.

    Args:
        a: Number from which to subtract.
        b: Number to subtract.

    Returns:
        float: Difference between a and b.

    Example:
        subtract(10, 5) -> 5.0
    """
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: First number.
        b: Second number.

    Returns:
        float: Product of a and b.

    Example:
        multiply(10, 5) -> 50.0
    """
    return a * b


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide the first number by the second number.

    Args:
        a: Dividend (number to be divided).
        b: Divisor (number to divide by).

    Returns:
        float: Quotient of a divided by b.

    Raises:
        ValueError: If the divisor is zero.

    Example:
        divide(10, 5) -> 2.0
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")

    return a / b


@mcp.tool()
def modulus(a: float, b: float) -> float:
    """Calculate the remainder after division.

    Args:
        a: Dividend (number to be divided).
        b: Divisor (number to divide by).

    Returns:
        float: Remainder after dividing a by b.

    Raises:
        ValueError: If the divisor is zero.

    Example:
        modulus(10, 3) -> 1.0
    """
    if b == 0:
        raise ValueError("Cannot calculate modulus with zero divisor.")

    return a % b


if __name__ == "__main__":
    mcp.run("stdio")
