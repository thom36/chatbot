from typing import List

from lancedb.pydantic import LanceModel


class ChunkMetadataTemplate(LanceModel):
    filename: str | None = None
    page_numbers: List[int] | None = None
    title: str | None = None