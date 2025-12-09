import lancedb


class DBManager:
  def __init__(self, template):
    self.db = lancedb.connect("data/lancedb")
    self.table = self.create_table(template)

  def create_table(self, template):
    table = self.db.create_table("docling", schema=template, mode="overwrite")
    return table

  def add_chunks(self, chunks):
    self.table.add(chunks)