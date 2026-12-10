from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(a: int, b: int) -> int:
    """_summary_
    Add two numbers together
    """
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """
    Multiply two numbers together
    """
    return a * b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """
    Subtract two numbers together
    """
    return a - b

@mcp.tool()
def divide(a: int, b: int) -> int:
    """
    Divide two numbers together
    """
    return a / b
#The transport="stdio" argument tells the server to:

#Use standard input/output (stdin and stdout) to receive and respond to tool function calls.
if __name__ == "__main__":
    mcp.run(transport="stdio")