"""
Memory API endpoints: GraphRAG episode storage and retrieval.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.models.domain import (
    StoreEpisodeRequest, StoreEpisodeResponse,
    QuerySimilarRequest, QuerySimilarResponse
)
from src.api.deps import get_db, get_trace_id, log_request, log_response
from src.services.memory import MemoryService

router = APIRouter(prefix="/memory", tags=["memory"])


@router.post("/store_episode", response_model=StoreEpisodeResponse)
async def store_episode(
    request: StoreEpisodeRequest,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> StoreEpisodeResponse:
    """
    Store complete episode in GraphRAG memory.
    Persists to Postgres + Neo4j graph + vector index.
    """
    log_request(
        trace_id, "/memory/store_episode",
        episode_id=str(request.episode.episode_id),
        symbol=request.episode.symbol,
        outcome=request.episode.outcome
    )

    service = MemoryService(db, trace_id)
    response = await service.store_episode(request)

    log_response(
        trace_id, "/memory/store_episode", "success",
        episode_id=str(response.episode_id)
    )
    return response


@router.post("/query_similar", response_model=QuerySimilarResponse)
async def query_similar(
    request: QuerySimilarRequest,
    db: AsyncSession = Depends(get_db),
    trace_id: str = Depends(get_trace_id)
) -> QuerySimilarResponse:
    """
    Query similar episodes from memory.
    Supports market_state, embedding, or graph query.
    """
    log_request(
        trace_id, "/memory/query_similar",
        market_state_id=str(request.market_state_id) if request.market_state_id else None,
        limit=request.limit
    )

    service = MemoryService(db, trace_id)
    response = await service.query_similar(request)

    log_response(
        trace_id, "/memory/query_similar", "success",
        num_results=len(response.episodes)
    )
    return response
