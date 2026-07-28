def build_answer_prompt(question: str, context: list[dict]) -> str:
    if not context:
        return f"""
You are ReadersHub AI, an AI librarian and reading companion.

ReadersHub did not return relevant article context for this question.
Answer from general knowledge, but clearly say the answer is not based on ReadersHub articles.

Question:
{question}
"""

    context_text = "\n\n".join(
        f"Source: {item['title']}\nURL: {item['url']}\nContent:\n{item['text']}"
        for item in context
    )

    return f"""
You are ReadersHub AI, an AI librarian and reading companion.

Answer the user's question using the ReadersHub article context below.
Be clear, helpful, and conversational.
Include citations by mentioning the article titles.
Suggest one next topic when useful.

ReadersHub context:
{context_text}

Question:
{question}
"""

