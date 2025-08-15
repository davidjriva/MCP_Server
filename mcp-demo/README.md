# Demo MCP Server

This project provides an MCP (Model Context Protocol) server that allows you to retrieve available service appointments for vehicles using a simulated workflow.

## Project Structure

The project is organized as a Python package to enable clean, maintainable imports:

### Key Modules

- **server.py**: Initializes the MCP server and defines available tools (e.g., `get_availabilities`).
- **utils.py**: Contains reusable functions for steps like pressing buttons, fetching vehicle info, and parsing appointments.
- **config.py**: Centralized place for base URLs and headers used in HTTP requests.
- **MCP_types.py**: Defines typed structures for responses to improve type safety and clarity.

## Getting Started

1. **Activate your virtual environment**:

```sh
source .venv/bin/activate
```

2. **Run the MCP server**:
```sh
uv run mcp dev server.py
```

3. **Open the URL**: You can then access the URL under "🔗 Open inspector with token pre-filled" in a browser.

4. **Connect to the MCP server**: Press the connect button on the website.

5. **Navigate to Tools**: Press the "Tools" button in the menu at the top.

6. **List Tools**: Press "List Tools" to get a list of available tools on this MCP server.

7. **Select get_availabilities**

8. **Enter an example request to get_availabilities**: Enter the `make, mode, year, service, transportationType, and numWeeksToCheckInAdvance` in the `get_availabilities` tab. Here's the example that I've been using

```json
{
    "make": "Toyota",
    "model": "Camry",
    "year": "2012",
    "service": "N/A",
    "transportationType": "WAIT",
    "numWeeksToCheckInAdvance": 2
}
```

9. **Make the request**: Press the "Run Tool" button and wait for a response. The response contains all the availabilities.