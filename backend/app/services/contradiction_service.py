
import re

OPPOSITE_TERMS = {
    "increase": "decrease",
    "increases": "decreases",
    "increased": "decreased",
    "improve": "worsen",
    "improves": "worsens",
    "improved": "worsened",
    "effective": "ineffective",
    "efficient": "inefficient",
    "positive": "negative",
    "higher": "lower",
    "high": "low",
    "better": "worse",
    "success": "failure",
    "safe": "unsafe",
    "accurate": "inaccurate",
    "supports": "opposes",
    "allow": "prevent",
    "allows": "prevents",
    "requires": "does not require"
}

STOP_WORDS = {
    "the", "and", "for", "with", "from",
    "this", "that", "are", "was", "were",
    "has", "have", "been", "into", "their",
    "they", "them", "which", "when", "where",
    "what", "about", "also", "such"
}


def split_sentences(content: str):
    sentences = re.split(r"(?<=[.!?])\s+", content)

    return [
        sentence.strip()
        for sentence in sentences
        if len(sentence.split()) >= 6
    ]


def get_keywords(sentence: str):
    words = re.findall(r"\b[a-zA-Z]{4,}\b", sentence.lower())

    return {
        word for word in words
        if word not in STOP_WORDS
        and word not in OPPOSITE_TERMS
        and word not in OPPOSITE_TERMS.values()
    }


def find_opposite_terms(sentence_a: str, sentence_b: str):
    words_a = set(re.findall(r"\b[a-zA-Z]+\b", sentence_a.lower()))
    words_b = set(re.findall(r"\b[a-zA-Z]+\b", sentence_b.lower()))

    matches = []

    for word, opposite in OPPOSITE_TERMS.items():
        if word in words_a and opposite in words_b:
            matches.append((word, opposite))

        elif opposite in words_a and word in words_b:
            matches.append((opposite, word))

    return matches


def detect_contradictions(sources: list):
    source_sentences = []

    for source in sources:
        if source.get("extraction_status") != "success":
            continue

        content = source.get("content", "")

        for sentence in split_sentences(content):
            source_sentences.append({
                "sentence": sentence,
                "url": source.get("url", ""),
                "title": source.get("title", "")
            })

    possible_conflicts = []

    for i in range(len(source_sentences)):
        for j in range(i + 1, len(source_sentences)):

            first = source_sentences[i]
            second = source_sentences[j]

            # Compare different sources only
            if first["url"] == second["url"]:
                continue

            keywords_a = get_keywords(first["sentence"])
            keywords_b = get_keywords(second["sentence"])

            if not keywords_a or not keywords_b:
                continue

            common_keywords = keywords_a.intersection(keywords_b)

            # Require shared topic words
            if len(common_keywords) < 2:
                continue

            opposite_matches = find_opposite_terms(
                first["sentence"],
                second["sentence"]
            )

            if not opposite_matches:
                continue

            possible_conflicts.append({
                "source_a": {
                    "title": first["title"],
                    "url": first["url"],
                    "statement": first["sentence"]
                },
                "source_b": {
                    "title": second["title"],
                    "url": second["url"],
                    "statement": second["sentence"]
                },
                "common_keywords": sorted(common_keywords),
                "opposite_terms": opposite_matches,
                "status": "possible_conflict"
            })

    return {
        "total_possible_conflicts": len(possible_conflicts),
        "possible_conflicts": possible_conflicts,
        "method": "Rule-based keyword and opposite-term matching",
        "note": (
            "These are potential conflicts, not verified contradictions. "
            "Context and meaning require further examination."
        )
    }
