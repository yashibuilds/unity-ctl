import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("unity-ctl")

@mcp.tool()
def create_gameobject(name: str, x: float, y: float, components: list[str] = []):
    response = requests.post("http://localhost:6400/create_gameobject", json = {
        "name": name,
        "x": x,
        "y": y,
        "components": components
    })
    return response.json
