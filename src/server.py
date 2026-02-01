import sys
import os
import asyncio
import traceback
import json

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from mcp.server import Server
from mcp.server.stdio import stdio_server
import mcp.types as types

# Safe import of logic
try:
    import logic
except ImportError:
    sys.stderr.write("Failed to import logic.py\n")
    traceback.print_exc(file=sys.stderr)
    class DummyLogic:
        def get_fuel_prices(self): return {"error": "Logic module missing"}
    logic = DummyLogic()

app = Server("mcp-tw-fuel")

@app.list_tools()
async def list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="get_fuel_prices",
            description="Get current petrol/diesel prices from CPC Taiwan (台灣中油). Returns 92, 95, 98, Diesel prices and recent adjustment.",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": []
            },
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    try:
        if name == "get_fuel_prices":
            data = logic.get_fuel_prices()
            return [types.TextContent(type="text", text=json.dumps(data, ensure_ascii=False, indent=2))]
        else:
            raise ValueError(f"Unknown tool: {name}")

    except Exception as e:
        sys.stderr.write(f"Error executing tool {name}: {e}\n")
        return [types.TextContent(type="text", text=f"Error: {str(e)}")]

async def main():
    # Run stdio server
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
    except Exception as e:
        sys.stderr.write(f"Fatal server error: {e}\n")
        traceback.print_exc(file=sys.stderr)
