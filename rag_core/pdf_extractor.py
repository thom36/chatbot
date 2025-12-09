import tempfile

import fitz
import requests
from langchain_core.documents import Document


class PdfExtractor:

  def __init__(self) -> None:
    pass

  def extract(self, pdf_links):
    docs = []
    for url in pdf_links:
      if url.startswith("http"):
        r = requests.get(url, stream=True)
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
        tmp.write(r.content)
        tmp.close()
        path = tmp.name
      else:
        path = url

      with fitz.open(path) as pdf:
        for page_number, page in enumerate(pdf):
          text = page.get_text("text")
          if text.strip():
            docs.append(Document(page_content=text,
                        metadata={"source": url, "page": page_number}))
    return docs