import arxiv
import requests

from .provider import Provider


class PdfProvider(Provider):
    def __init__(self):
        pass

    def search_from_arxiv(self, query, max_results=10):
        pdf_links = []
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.Relevance,
            sort_order=arxiv.SortOrder.Descending
        )
        for result in search.results():
            if result.pdf_url:
                pdf_links.append(result.pdf_url)
        return pdf_links

    def search_from_hal(self, query, max_results):
      url = "https://api.archives-ouvertes.fr/search/"
      params = {
          "q": query,
          "wt": "json",
          "rows": max_results,
          "fl": "halId_s,title_s"
      }

      r = requests.get(url, params=params)
      data = r.json()

      raw_links = [
          f"https://hal.science/{doc['halId_s']}/document"
          for doc in data.get('response', {}).get('docs', [])
          if 'halId_s' in doc
      ]

      print(f"{len(raw_links)} liens détectés sur HAL pour '{query}'")

      valid_pdfs = []

      for link in raw_links:
          try:
              head = requests.head(link, allow_redirects=True, timeout=5)
              content_type = head.headers.get("Content-Type", "")
              if "pdf" in content_type.lower():
                  valid_pdfs.append(link)
          except requests.RequestException:
              pass

      return valid_pdfs

    def search(self, query, max_results):
      arxiv_links = self.search_from_arxiv(query, max_results)
      hal_links = self.search_from_hal(query, max_results)
      return arxiv_links + hal_links