"""
GraphRAG memory store interface and stub implementation.
Interfaces with Neo4j + vector index for episode memory.
"""
from typing import Dict, Any, List, Optional, Protocol
from uuid import UUID
from src.models.domain import Episode, SimilarEpisode


class GraphMemoryStore(Protocol):
    """Interface for GraphRAG memory store."""

    async def store_episode(
        self, episode: Episode, embedding: Optional[List[float]] = None
    ) -> UUID:
        """Store episode in graph + vector index."""
        ...

    async def query_similar(
        self,
        embedding: Optional[List[float]] = None,
        graph_query: Optional[Dict[str, Any]] = None,
        limit: int = 10
    ) -> List[SimilarEpisode]:
        """Query similar episodes."""
        ...

    async def get_episode(self, episode_id: UUID) -> Optional[Episode]:
        """Retrieve episode by ID."""
        ...


class StubGraphMemoryStore:
    """Stub implementation using in-memory storage."""

    def __init__(self):
        self._episodes: Dict[UUID, Episode] = {}
        self._embeddings: Dict[UUID, List[float]] = {}

    async def store_episode(
        self, episode: Episode, embedding: Optional[List[float]] = None
    ) -> UUID:
        """Store episode in memory."""
        self._episodes[episode.episode_id] = episode
        if embedding:
            self._embeddings[episode.episode_id] = embedding
        return episode.episode_id

    async def query_similar(
        self,
        embedding: Optional[List[float]] = None,
        graph_query: Optional[Dict[str, Any]] = None,
        limit: int = 10
    ) -> List[SimilarEpisode]:
        """Return dummy similar episodes."""
        # For stub, just return empty list
        # In real implementation, would use vector similarity + graph traversal
        return []

    async def get_episode(self, episode_id: UUID) -> Optional[Episode]:
        """Retrieve episode from memory."""
        return self._episodes.get(episode_id)

    async def clear(self):
        """Clear all stored episodes (for testing)."""
        self._episodes.clear()
        self._embeddings.clear()
