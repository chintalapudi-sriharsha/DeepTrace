
from urllib.parse import urlparse


TRUSTED_DOMAINS = [
    "gov",
    "edu",
    "ac.uk",
    "ac.in",
    "nature.com",
    "science.org",
    "ieee.org",
    "springer.com",
    "sciencedirect.com",
    "pubmed.ncbi.nlm.nih.gov",
    "who.int",
    "ibm.com"
]


def calculate_domain_score(url: str) -> int:
    domain = urlparse(url).netloc.lower()
    domain = domain.removeprefix("www.")

    for trusted in TRUSTED_DOMAINS:
        if domain == trusted or domain.endswith("." + trusted):
            return 40

    return 20


def calculate_content_score(source: dict) -> int:
    content = source.get("content", "").strip()

    if len(content) >= 3000:
        return 30
    elif len(content) >= 1000:
        return 20
    elif len(content) > 0:
        return 10

    return 0


def calculate_relevance_score(question: str, source: dict) -> int:
    question_words = set(question.lower().split())

    source_text = (
        source.get("title", "") + " " +
        source.get("snippet", "") + " " +
        source.get("content", "")[:3000]
    ).lower()

    if not question_words:
        return 0

    matched_words = sum(
        1 for word in question_words
        if len(word) > 2 and word in source_text
    )

    relevant_words = sum(
        1 for word in question_words
        if len(word) > 2
    )

    if relevant_words == 0:
        return 0

    relevance_ratio = matched_words / relevant_words

    return round(relevance_ratio * 30)


def score_sources(question: str, sources: list) -> list:
    scored_sources = []

    for source in sources:
        domain_score = calculate_domain_score(source.get("url", ""))
        content_score = calculate_content_score(source)

        relevance_score = calculate_relevance_score(
            question,
            source
        )

        total_score = (
            domain_score +
            content_score +
            relevance_score
        )

        updated_source = source.copy()

        updated_source["quality_score"] = total_score
        updated_source["quality_details"] = {
            "domain_score": domain_score,
            "content_score": content_score,
            "relevance_score": relevance_score
        }

        scored_sources.append(updated_source)

    return sorted(
        scored_sources,
        key=lambda item: item["quality_score"],
        reverse=True
    )
