"""
MCP Ideas Server - A Model Context Protocol server for managing app ideas.
"""

import sys
from typing import Optional

from mcp.server.fastmcp import FastMCP

from ideas_store import IdeasStore

# Initialize the MCP server and ideas store
mcp = FastMCP("Ideas Server")
store = IdeasStore()


@mcp.tool()
def create_idea(title: str, description: str, tags: Optional[list[str]] = None) -> dict:
    """
    Create a new app idea.

    Args:
        title: The title of the idea
        description: A detailed description of the idea
        tags: Optional list of tags to categorize the idea

    Returns:
        The created idea with its generated ID and timestamps
    """
    idea = store.create(title, description, tags)
    return {"success": True, "idea": idea}


@mcp.tool()
def list_ideas(tag_filter: Optional[str] = None) -> dict:
    """
    List all stored ideas.

    Args:
        tag_filter: Optional tag to filter ideas by

    Returns:
        A list of all ideas matching the filter
    """
    ideas = store.list_all(tag_filter)
    return {"success": True, "count": len(ideas), "ideas": ideas}


@mcp.tool()
def get_idea(idea_id: str) -> dict:
    """
    Get a specific idea by its ID.

    Args:
        idea_id: The unique identifier of the idea

    Returns:
        The idea if found, or an error message
    """
    idea = store.get(idea_id)
    if idea:
        return {"success": True, "idea": idea}
    return {"success": False, "error": f"Idea with ID '{idea_id}' not found"}


@mcp.tool()
def edit_idea(
    idea_id: str,
    title: Optional[str] = None,
    description: Optional[str] = None,
    tags: Optional[list[str]] = None,
) -> dict:
    """
    Update an existing idea.

    Args:
        idea_id: The unique identifier of the idea to update
        title: Optional new title
        description: Optional new description
        tags: Optional new list of tags

    Returns:
        The updated idea if successful, or an error message
    """
    if title is None and description is None and tags is None:
        return {"success": False, "error": "At least one field must be provided to update"}

    idea = store.update(idea_id, title, description, tags)
    if idea:
        return {"success": True, "idea": idea}
    return {"success": False, "error": f"Idea with ID '{idea_id}' not found"}


@mcp.tool()
def delete_idea(idea_id: str) -> dict:
    """
    Delete an idea by its ID.

    Args:
        idea_id: The unique identifier of the idea to delete

    Returns:
        Success status and confirmation message
    """
    if store.delete(idea_id):
        return {"success": True, "message": f"Idea '{idea_id}' deleted successfully"}
    return {"success": False, "error": f"Idea with ID '{idea_id}' not found"}


def main():
    """Entry point for the MCP server."""
    # Redirect any print statements to stderr to keep stdout clean for MCP
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
