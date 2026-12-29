# Legal Reasoning Lab: modified 2026-12-29; local derivative of RTR aia-rag 97a24ea9bac7. See FORK-CHANGES.md.
from typing import List
from pydantic import BaseModel, RootModel


class RelevantChunk(BaseModel):
    id: str
    title: str
    content: str
    num_tokens: int
    skip: bool
    position: int
    skip_reason: str = ""


class Source(BaseModel):
    id: str
    dataset_id: str
    dataset_sha256: str
    content: str
    score: float
    title: str = ""
    relevantChunks: List[RelevantChunk] = []
    num_tokens: int
    skip: bool
    position: int
    skip_reason: str = ""


class SourceList(RootModel[List[Source]]):
    root: List[Source]
