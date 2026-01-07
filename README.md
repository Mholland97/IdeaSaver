# MCP Ideas Server

A Model Context Protocol server for storing and managing app ideas.

## Quick Start

### Local Development

```bash
# Install dependencies
pip install -e .

# Run the server
python server.py
```

### Docker

```bash
# Build and run
docker-compose up -d

# Or manually
docker build -t idea-mcp .
docker run -it --rm -v idea-data:/app/data idea-mcp
```

## MCP Tools

| Tool | Description |
|------|-------------|
| `create_idea` | Create a new idea with title, description, and tags |
| `list_ideas` | List all stored ideas |
| `get_idea` | Get a specific idea by ID |
| `edit_idea` | Update an existing idea |
| `delete_idea` | Remove an idea |

## Claude Desktop Integration

Add to your Claude Desktop config (`%APPDATA%\Claude\claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "ideas": {
      "command": "docker",
      "args": ["run", "-i", "--rm", "-v", "idea-data:/app/data", "idea-mcp"]
    }
  }
}
```
