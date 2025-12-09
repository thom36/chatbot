from lancedb.embeddings import get_registry

from .answer_generator_openai import AnswerGeneratorOpenAI
from .chunk_processor import ChunkProcessor
from .chunk_template_factory import ChunkTemplateFactory
from .context_generator import ContextGenerator
from .db_manager import DBManager
from .pdf_extractor import PdfExtractor
from .pdf_provider import PdfProvider
from .prompt_generator import PromptGenerator
from .rag_pipeline import RagPipeline


def build_rag_pipeline():
  pdf_provider = PdfProvider()
  pdf_extractor = PdfExtractor()
  func = get_registry().get("sentence-transformers").create()
  chunk_template_factory = ChunkTemplateFactory()
  chunk_template = chunk_template_factory.make_chunk_schema(func)
  db_manager = DBManager(chunk_template)
  chunk_processor = ChunkProcessor(chunk_template, func)
  context_generator = ContextGenerator()
  prompt_generator = PromptGenerator()
  answer_generator = AnswerGeneratorOpenAI(model="gpt-4.1")

  return RagPipeline(
      pdf_provider = pdf_provider,
      pdf_extractor = pdf_extractor,
      chunk_processor = chunk_processor,
      context_generator = context_generator,
      prompt_generator = prompt_generator,
      answer_generator = answer_generator,
      db_manager = db_manager
  )