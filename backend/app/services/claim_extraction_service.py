
import re


CLAIM_INDICATORS = [
    "requires", "improves", "reduces", "increases",
    "decreases", "helps", "causes", "affects",
    "depends", "provides", "supports", "demonstrates",
    "shows", "results in", "leads to", "is important",
    "is used", "can improve", "can reduce",
    "can increase", "can cause"
]


def clean_sentence(sentence: str) -> str:
    sentence = sentence.strip()

    # Remove bullet points and numbered list markers.
    sentence = re.sub(
        r"^\s*(?:[-*•]\s*|\d+[.)]\s*)",
        "",
        sentence
    )

    # Remove short labels such as "Data Collection:".
    sentence = re.sub(
        r"^[A-Za-z][A-Za-z0-9 /&()-]{1,35}:\s+",
        "",
        sentence
    )

    return re.sub(r"\s+", " ", sentence).strip()


def extract_sentences(content: str):
    sentences = []

    for line in re.split(r"[\r\n]+", content):

        line = line.strip()

        if not line:
            continue

        parts = re.split(r"(?<=[.!?])\s+", line)

        for part in parts:

            sentence = clean_sentence(part)

            # Ignore incomplete sentence fragments.
            if not re.search(r"[.!?]$", sentence):
                continue

            word_count = len(sentence.split())

            if 8 <= word_count <= 60:
                sentences.append(sentence)

    return sentences


def extract_claims(sources: list):

    claims = []
    seen_claims = set()

    for source in sources:

        if source.get("extraction_status") != "success":
            continue

        content = source.get("content", "")

        if not isinstance(content, str) or not content.strip():
            continue

        for sentence in extract_sentences(content):

            sentence_lower = sentence.lower()

            matched_indicators = [
                indicator
                for indicator in CLAIM_INDICATORS
                if re.search(
                    r"\b" + re.escape(indicator) + r"\b",
                    sentence_lower
                )
            ]

            if not matched_indicators:
                continue

            normalized = sentence.lower()

            if normalized in seen_claims:
                continue

            seen_claims.add(normalized)

            claims.append({
                "claim": sentence,
                "evidence": sentence,
                "source_title": source.get("title", ""),
                "source_url": source.get("url", ""),
                "matched_indicators": matched_indicators,
                "extraction_method": "Rule-based sentence matching"
            })

    return {
        "total_claims": len(claims),
        "claims": claims[:50],
        "method": "Rule-based sentence extraction",
        "note": (
            "These are candidate claims identified through "
            "sentence and keyword matching. They are not "
            "independently verified facts."
        )
    }
