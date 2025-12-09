from typing import List

from lancedb.embeddings import EmbeddingFunction
from langchain_core.documents import Document

from .chunk_metadata_template import ChunkMetadataTemplate


class ChunkProcessor:
    def __init__(self, ChunkSchema, embed_func: EmbeddingFunction):
        self.ChunkSchema = ChunkSchema
        self.embed_func = embed_func

    def process(self, chunks: List[Document]):
        processed_chunks = []
        for chunk in chunks:
            metadata = ChunkMetadataTemplate(
                filename=chunk.metadata.get("source"),
                page_numbers=[chunk.metadata.get("page")] if chunk.metadata.get("page") is not None else None,
                title=chunk.metadata.get("title")
            )

            vector = self.embed_func.generate_embeddings([chunk.page_content])[0]

            chunk_obj = self.ChunkSchema(
                text=chunk.page_content,
                vector=vector,
                metadata=metadata
            )
            processed_chunks.append(chunk_obj)
        return processed_chunks