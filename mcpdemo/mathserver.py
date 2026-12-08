from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Math")

@mcp.tool()
def add(a:int,b:int)->int:
    """
    Add two numbers together.
    
    Args:
        a (int): The first number.
        b (int): The second number.

    returns:
        int: The sum of a and b.
    """
    return a+b

@mcp.tool()
def multiply(a:int,b:int)->int:
    """
    Multiply two numbers together.
    
    Args:
        a (int): The first number.
        b (int): The second number.

    returns:
        int: The product of a and b.
    """
    return a*b

if __name__=="__main__":
    mcp.run(transport="stdio")