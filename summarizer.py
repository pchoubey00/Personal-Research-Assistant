import ollama

def summarize_topic_with_sources(topic: str, sources: list[dict]) -> str:
    formatted_sources = "\n\n".join(
        [
            f"Title: {s['title']}\nURL: {s['url']}\nSnippet: {s['snippet']}"
            for s in sources
        ]
    )

    prompt = f"""
You are a research assistant.

The user wants research on this topic:
{topic}

Here are web search results:
{formatted_sources}

Write a structured research summary with:
1. A short overview
2. 3 key points
3. 3 follow-up questions worth researching

Only use the information from the provided search results.
Prefer synthesizing across multiple distinct sources. If sources repeat the same domain, note that in the summary.
Be clear and organized.
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]