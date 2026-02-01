# Taiwan Fuel Price MCP Server (mcp-tw-fuel)

A Model Context Protocol (MCP) server that provides real-time fuel prices (Petrol/Diesel) from CPC Corporation, Taiwan (台灣中油).

## 🇹🇼 Features
- **Real-time Prices**: Fetches current 92, 95, 98 Unleaded, and Diesel prices.
- **Price Adjustments**: Shows the latest price change (e.g., "Increase 0.3").
- **Official Data**: Sources directly from CPC's Open Data API.

## 🛠 Installation

### 1. Prerequisites
- Python 3.10+
- `uv` or `pip`

### 2. Setup
```bash
cd projects/mcp-tw-fuel
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ⚙️ Configuration

### Claude Desktop
Add this to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "tw-fuel": {
      "command": "/absolute/path/to/projects/mcp-tw-fuel/.venv/bin/python",
      "args": [
        "/absolute/path/to/projects/mcp-tw-fuel/src/server.py"
      ]
    }
  }
}
```

### Dive (Molt/Clawdbot)
See the "Dive Configuration" section in the final report.

## 📊 Tools

### `get_fuel_prices`
Returns a JSON object with:
- `effective_date`: Date the price became effective.
- `adjustment`: Recent change description.
- `prices`: Dictionary of fuel types and prices (NTD/Liter).

## License
MIT
