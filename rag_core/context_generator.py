class ContextGenerator:

  def __init__(self):
    pass

  def generate_context(self, query, table, n):
    results_df = table.search(query).limit(n).to_pandas()
    # df = results.to_pandas()
    # context = "\n\n".join(df["text"].tolist())
    context_list = results_df["text"].tolist()
    return context_list