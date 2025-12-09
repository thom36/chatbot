from langchain_text_splitters import RecursiveCharacterTextSplitter


class RagPipeline:

  def __init__(
      self,
      pdf_provider,
      pdf_extractor,
      chunk_processor,
      context_generator,
      prompt_generator,
      answer_generator,
      db_manager
  ):
    self.pdf_provider = pdf_provider
    self.pdf_extractor = pdf_extractor
    self.chunk_processor = chunk_processor
    self.context_generator = context_generator
    self.prompt_generator = prompt_generator
    self.answer_generator = answer_generator
    self.db_manager = db_manager
    self.is_indexed = False

  def index_all_pdfs(self, subject, max_results):
    pdf_links = self.pdf_provider.search_from_arxiv(subject, max_results)
    all_documents = self.pdf_extractor.extract(pdf_links)

    text_splitter = RecursiveCharacterTextSplitter(
      chunk_size=8191,
      chunk_overlap=80
    )

    chunks = text_splitter.split_documents(all_documents)
    processed_chunks = self.chunk_processor.process(chunks)
    self.db_manager.add_chunks(processed_chunks)

  def ask(self, query, nb_docs, max_tokens, temp):
    if not query.strip():
      raise ValueError("Empty Question")
    context_chunks = self.context_generator.generate_context(query, self.db_manager.table, nb_docs)
    context_str = "\n\n".join(context_chunks)
    prompt = self.prompt_generator.get_prompt(query, context_str)
    answer = self.answer_generator.generate_response(prompt, max_tokens, temp)

    return answer