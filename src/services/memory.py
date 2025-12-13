"""
Memory service: handles GraphRAG episode storage and retrieval.
"""
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.domain import (
    StoreEpisodeRequest, StoreEpisodeResponse,
    QuerySimilarRequest, QuerySimilarResponse
)
from src.adapters.graph_memory import StubGraphMemoryStore
from src.config.logging import get_logger

logger = get_logger(__name__)


class MemoryService:
    """Service for memory operations."""

    def __init__(self, db: AsyncSession, trace_id: str):
        self.db = db
        self.trace_id = trace_id
        self.graph_store = StubGraphMemoryStore()

    async def store_episode(
        self, request: StoreEpisodeRequest
    ) -> StoreEpisodeResponse:
        """Store episode in memory."""
        episode = request.episode

        # TODO: Persist to Postgres
        # TODO: Store in Neo4j graph
        # TODO: Generate embedding and store in vector index

        # For now, just use stub
        episode_id = await self.graph_store.store_episode(episode)

        logger.info(
            "episode_stored",
            extra={
                "trace_id": self.trace_id,
                "episode_id": str(episode_id),
                "outcome": episode.outcome
            }
        )

        return StoreEpisodeResponse(episode_id=episode_id)

    async def query_similar(
        self, request: QuerySimilarRequest
    ) -> QuerySimilarResponse:
        """Query similar episodes."""
        # TODO: Fetch market_state if provided
        # TODO: Generate embedding if needed
        # TODO: Query vector index + graph

        # For now, just use stub
        similar = await self.graph_store.query_similar(
            embedding=request.embedding,
            graph_query=request.graph_query,
            limit=request.limit
        )

        logger.info(
            "similar_query",
            extra={
                "trace_id": self.trace_id,
                "num_results": len(similar),
                "limit": request.limit
            }
        )

        return QuerySimilarResponse(episodes=similar)
