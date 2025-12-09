from lancedb.pydantic import LanceModel, Vector

from .chunk_metadata_template import ChunkMetadataTemplate


class ChunkTemplateFactory:

  def __init__(self):
    pass

  def make_chunk_schema(self, func):
      class Chunk(LanceModel):
          text: str = func.SourceField()
          vector: Vector(func.ndims()) = func.VectorField()
          metadata: ChunkMetadataTemplate = ChunkMetadataTemplate()
      return Chunk