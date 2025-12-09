class ChunkProvider:

  def __init__(self, chunker):
    self.chunker = chunker

  def get_chunks(self, document):
    chunk_iter = self.chunker.chunk(dl_doc=document)
    chunks = list(chunk_iter)
    return chunks