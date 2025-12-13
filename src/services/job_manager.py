"""
Async job manager using Redis or in-memory fallback.
Tracks status of long-running async operations.
"""
from datetime import datetime
from typing import Dict, Any, Optional
from uuid import uuid4
import json

from src.models.domain import Job
from src.config.logging import get_logger

logger = get_logger(__name__)


class JobManager:
    """
    Manage async jobs with Redis backend (or in-memory fallback).
    """

    def __init__(self, redis_client=None):
        """
        Initialize job manager.

        Args:
            redis_client: Optional Redis client. If None, uses in-memory storage.
        """
        self.redis = redis_client
        self._memory_store: Dict[str, Dict[str, Any]] = {}

    async def create_job(
        self,
        job_type: str,
        input_data: Dict[str, Any],
        trace_id: Optional[str] = None
    ) -> str:
        """
        Create new job.

        Returns:
            job_id: Unique job identifier
        """
        job_id = str(uuid4())
        now = datetime.utcnow()

        job_data = {
            "job_id": job_id,
            "job_type": job_type,
            "status": "pending",
            "input_data": input_data,
            "output_data": None,
            "error": None,
            "trace_id": trace_id,
            "created_at": now.isoformat(),
            "updated_at": now.isoformat()
        }

        await self._save_job(job_id, job_data)

        logger.info(
            "job_created",
            extra={
                "job_id": job_id,
                "job_type": job_type,
                "trace_id": trace_id
            }
        )

        return job_id

    async def update_job_status(
        self,
        job_id: str,
        status: str,
        output_data: Optional[Dict[str, Any]] = None,
        error: Optional[str] = None
    ):
        """Update job status and output."""
        job_data = await self._get_job_data(job_id)
        if not job_data:
            raise ValueError(f"Job {job_id} not found")

        job_data["status"] = status
        job_data["updated_at"] = datetime.utcnow().isoformat()

        if output_data is not None:
            job_data["output_data"] = output_data

        if error is not None:
            job_data["error"] = error

        await self._save_job(job_id, job_data)

        logger.info(
            "job_updated",
            extra={
                "job_id": job_id,
                "status": status,
                "has_error": error is not None
            }
        )

    async def get_job(self, job_id: str) -> Optional[Job]:
        """Get job by ID."""
        job_data = await self._get_job_data(job_id)
        if not job_data:
            return None

        return Job(**job_data)

    async def _save_job(self, job_id: str, job_data: Dict[str, Any]):
        """Save job to backend."""
        if self.redis:
            # Redis implementation
            key = f"job:{job_id}"
            await self.redis.set(
                key,
                json.dumps(job_data),
                ex=86400  # 24 hour TTL
            )
        else:
            # In-memory fallback
            self._memory_store[job_id] = job_data

    async def _get_job_data(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Get job data from backend."""
        if self.redis:
            # Redis implementation
            key = f"job:{job_id}"
            data = await self.redis.get(key)
            if data:
                return json.loads(data)
            return None
        else:
            # In-memory fallback
            return self._memory_store.get(job_id)

    async def clear_job(self, job_id: str):
        """Remove job from storage."""
        if self.redis:
            key = f"job:{job_id}"
            await self.redis.delete(key)
        else:
            self._memory_store.pop(job_id, None)


# Singleton instance (can be initialized with Redis in main.py)
_job_manager_instance: Optional[JobManager] = None


def get_job_manager() -> JobManager:
    """Get global job manager instance."""
    global _job_manager_instance
    if _job_manager_instance is None:
        _job_manager_instance = JobManager()
    return _job_manager_instance


def init_job_manager(redis_client=None):
    """Initialize job manager with Redis client."""
    global _job_manager_instance
    _job_manager_instance = JobManager(redis_client)
