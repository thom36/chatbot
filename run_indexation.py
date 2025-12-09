from rag_core.builder import build_rag_pipeline


def run_indexation():
    print("🔄 Building pipeline...")
    pipeline = build_rag_pipeline()

    print("📘 Starting PDF indexation...")
    count = pipeline.index_all_pdfs("sustainable finance", 100)

    print(f"✅ Indexation terminée : {count} PDF indexés.")

if __name__ == "__main__":
    run_indexation()