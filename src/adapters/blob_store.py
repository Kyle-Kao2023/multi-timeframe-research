"""
Blob storage interface and stub implementation.
Stores artifacts like screenshots, logs, model outputs.
"""
from pathlib import Path
from typing import Dict, Any, Optional, Protocol
import json
import hashlib


class BlobStore(Protocol):
    """Interface for blob storage."""

    async def save(
        self, key: str, data: bytes, metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """Save blob and return reference URL."""
        ...

    async def get(self, ref: str) -> bytes:
        """Retrieve blob by reference."""
        ...

    async def get_metadata(self, ref: str) -> Optional[Dict[str, Any]]:
        """Get blob metadata."""
        ...


class LocalFSBlobStore:
    """Local filesystem blob storage implementation."""

    def __init__(self, base_path: str = "./data/blobs"):
        self.base_path = Path(base_path)
        self.base_path.mkdir(parents=True, exist_ok=True)
        self.metadata_path = self.base_path / "metadata.json"
        self._metadata: Dict[str, Dict[str, Any]] = {}
        self._load_metadata()

    def _load_metadata(self):
        """Load metadata index."""
        if self.metadata_path.exists():
            with open(self.metadata_path, "r") as f:
                self._metadata = json.load(f)

    def _save_metadata(self):
        """Save metadata index."""
        with open(self.metadata_path, "w") as f:
            json.dump(self._metadata, f, indent=2)

    async def save(
        self, key: str, data: bytes, metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """Save blob to local filesystem."""
        # Generate hash for content-addressable storage
        content_hash = hashlib.sha256(data).hexdigest()[:16]

        # Create reference
        ref = f"local://{key}/{content_hash}"

        # Save data
        file_path = self.base_path / key / content_hash
        file_path.parent.mkdir(parents=True, exist_ok=True)

        with open(file_path, "wb") as f:
            f.write(data)

        # Save metadata
        if metadata:
            self._metadata[ref] = metadata
            self._save_metadata()

        return ref

    async def get(self, ref: str) -> bytes:
        """Retrieve blob from local filesystem."""
        # Parse ref: "local://key/hash"
        parts = ref.replace("local://", "").split("/")
        file_path = self.base_path / "/".join(parts)

        with open(file_path, "rb") as f:
            return f.read()

    async def get_metadata(self, ref: str) -> Optional[Dict[str, Any]]:
        """Get blob metadata."""
        return self._metadata.get(ref)


class StubBlobStore:
    """In-memory stub implementation."""

    def __init__(self):
        self._blobs: Dict[str, bytes] = {}
        self._metadata: Dict[str, Dict[str, Any]] = {}

    async def save(
        self, key: str, data: bytes, metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """Save blob to memory."""
        ref = f"stub://{key}"
        self._blobs[ref] = data
        if metadata:
            self._metadata[ref] = metadata
        return ref

    async def get(self, ref: str) -> bytes:
        """Retrieve blob from memory."""
        return self._blobs.get(ref, b"")

    async def get_metadata(self, ref: str) -> Optional[Dict[str, Any]]:
        """Get blob metadata."""
        return self._metadata.get(ref)
