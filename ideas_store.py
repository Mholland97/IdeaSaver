"""
Ideas Store - JSON file persistence layer for app ideas.
"""

import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import Optional
import threading


class IdeasStore:
    """Thread-safe JSON file storage for app ideas."""

    def __init__(self, data_dir: str = "data"):
        self.data_path = Path(data_dir) / "ideas.json"
        self.data_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Create the ideas file if it doesn't exist."""
        if not self.data_path.exists():
            self._write_ideas([])

    def _read_ideas(self) -> list[dict]:
        """Read all ideas from the JSON file."""
        with self._lock:
            try:
                with open(self.data_path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                return []

    def _write_ideas(self, ideas: list[dict]) -> None:
        """Write ideas to the JSON file atomically."""
        with self._lock:
            temp_path = self.data_path.with_suffix(".tmp")
            with open(temp_path, "w", encoding="utf-8") as f:
                json.dump(ideas, f, indent=2, default=str)
            temp_path.replace(self.data_path)

    def create(self, title: str, description: str, tags: Optional[list[str]] = None) -> dict:
        """Create a new idea and return it."""
        ideas = self._read_ideas()
        
        new_idea = {
            "id": str(uuid.uuid4()),
            "title": title,
            "description": description,
            "tags": tags or [],
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
        }
        
        ideas.append(new_idea)
        self._write_ideas(ideas)
        return new_idea

    def list_all(self, tag_filter: Optional[str] = None) -> list[dict]:
        """List all ideas, optionally filtered by tag."""
        ideas = self._read_ideas()
        
        if tag_filter:
            ideas = [i for i in ideas if tag_filter.lower() in [t.lower() for t in i.get("tags", [])]]
        
        return ideas

    def get(self, idea_id: str) -> Optional[dict]:
        """Get a specific idea by ID."""
        ideas = self._read_ideas()
        for idea in ideas:
            if idea["id"] == idea_id:
                return idea
        return None

    def update(
        self,
        idea_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[list[str]] = None,
    ) -> Optional[dict]:
        """Update an existing idea and return it."""
        ideas = self._read_ideas()
        
        for i, idea in enumerate(ideas):
            if idea["id"] == idea_id:
                if title is not None:
                    ideas[i]["title"] = title
                if description is not None:
                    ideas[i]["description"] = description
                if tags is not None:
                    ideas[i]["tags"] = tags
                ideas[i]["updated_at"] = datetime.now().isoformat()
                
                self._write_ideas(ideas)
                return ideas[i]
        
        return None

    def delete(self, idea_id: str) -> bool:
        """Delete an idea by ID. Returns True if deleted, False if not found."""
        ideas = self._read_ideas()
        original_count = len(ideas)
        
        ideas = [i for i in ideas if i["id"] != idea_id]
        
        if len(ideas) < original_count:
            self._write_ideas(ideas)
            return True
        
        return False
