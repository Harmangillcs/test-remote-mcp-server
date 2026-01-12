from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator Server")

@mcp.tool
def add(a:int, b:int)-> int:
    """Add two numbers"""
    return a+b

@mcp.tool
def random_number(min_value:int=1, max_value:int=100)->int:
    """Generate a random number within a range.
    Args:
         min_value=1: minimum value default:1
         max_value=100: maximum value default:100
         """
    return random.randint(min_value,max_value)


@mcp.resource("info://server")
def server_info()-> str:
    """Get info abput this server"""
    info={
        "name": "Simple calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add","random_number"],
        "author": "Your Name"
    }
    return json.dumps(info, indent=2)


if __name__=="__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
    
