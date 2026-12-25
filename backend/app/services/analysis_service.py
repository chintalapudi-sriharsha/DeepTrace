from backend.app.services.llm_service import generate_response


def analyze_research(question: str, sources: list):

    source_text = ""

    for index, source in enumerate(sources, start=1):

        content = source.get("content", "")

        if not content:
            content = source.get("snippet", "")

        source_text += f"""
SOURCE {index}
Title: {source.get('title', '')}
URL: {source.get('url', '')}

Content:
{content[:5000]}

"""

    prompt = f"""
You are DeepTrace, an autonomous web research assistant.

Research question:
{question}

Analyze the following collected sources.

{source_text}

Perform these tasks:

1. Write an executive summary.
2. Identify the main findings.
3. Compare information across sources.
4. Identify contradictions or disagreements.
5. Identify missing information.
6. Mention limitations in the available evidence.
7. Provide source references using their source numbers.

Important rules:
- Do not invent facts.
- Do not invent citations.
- Distinguish evidence from assumptions.
- If evidence is insufficient, say so.
- Use simple, professional English.

Return a structured research report.
"""

    return generate_response(prompt)