
import re

RESEARCH_DIMENSIONS = {
    "applications": [
        "application", "applications", "use cases",
        "image recognition", "speech recognition",
        "natural language processing", "computer vision",
        "autonomous systems", "recommendation systems",
        "medical diagnosis", "forecasting"
    ],
    "limitations": [
        "limitations", "disadvantages", "drawbacks",
        "constraints", "weaknesses", "computational cost",
        "computational requirements", "lack of interpretability",
        "black box", "data requirements", "hardware limitations",
        "lack of transparency"
    ],
    "challenges": [
        "challenges", "overfitting", "underfitting",
        "data quality", "data quantity",
        "computational resources", "interpretability",
        "hyperparameter tuning", "scalability",
        "ethical issues", "bias", "adversarial attacks",
        "hardware limitations"
    ],
    "advantages": [
        "advantages", "benefits", "strengths",
        "automatic feature learning", "generalization",
        "high performance"
    ],
    "methods": [
        "methods", "methodology", "techniques",
        "approaches", "algorithms", "architectures"
    ],
    "future scope": [
        "future scope", "future work",
        "future directions", "future research"
    ]
}

STOP_WORDS = {
    "the", "is", "are", "was", "were",
    "what", "why", "how", "when", "where",
    "and", "or", "for", "from", "with",
    "about", "into", "this", "that",
    "using", "use", "used", "does"
}


def contains_term(text, term):
    pattern = r"(?<!\w)" + re.escape(term) + r"(?!\w)"
    return re.search(pattern, text) is not None


def detect_missing_information(question: str, sources: list):

    question_lower = question.lower()

    # Find requested research dimensions
    requested_dimensions = []

    for dimension in RESEARCH_DIMENSIONS:
        if contains_term(question_lower, dimension):
            requested_dimensions.append(dimension)

    # Collect available extracted webpage content
    source_contents = []

    for source in sources:
        content = source.get("content", "")

        if isinstance(content, str) and content.strip():
            source_contents.append(
                re.sub(r"\s+", " ", content.lower())
            )

    covered_dimensions = []
    missing_dimensions = []
    dimension_evidence = {}

    for dimension in requested_dimensions:

        terms = RESEARCH_DIMENSIONS[dimension]
        matched_terms = []
        matching_source_count = 0

        for content in source_contents:

            source_matches = [
                term for term in terms
                if contains_term(content, term)
            ]

            if source_matches:
                matching_source_count += 1
                matched_terms.extend(source_matches)

        matched_terms = sorted(set(matched_terms))

        dimension_evidence[dimension] = {
            "matched_terms": matched_terms,
            "matching_source_count": matching_source_count
        }

        if matched_terms:
            covered_dimensions.append(dimension)
        else:
            missing_dimensions.append(dimension)

    # Check individual question keywords
    question_words = set(
        word for word in re.findall(
            r"\b[a-zA-Z]{3,}\b",
            question_lower
        )
        if word not in STOP_WORDS
    )

    all_source_text = " ".join(source_contents)

    covered_words = [
        word for word in sorted(question_words)
        if contains_term(all_source_text, word)
    ]

    missing_words = [
        word for word in sorted(question_words)
        if word not in covered_words
    ]

    total_words = len(question_words)

    keyword_coverage = (
        round(len(covered_words) / total_words * 100, 2)
        if total_words else 0
    )

    total_dimensions = len(requested_dimensions)

    dimension_coverage = (
        round(
            len(covered_dimensions) / total_dimensions * 100,
            2
        )
        if total_dimensions else 0
    )

    return {
        "total_question_keywords": total_words,
        "covered_keywords": covered_words,
        "missing_keywords": missing_words,
        "coverage_percentage": keyword_coverage,
        "requested_dimensions": requested_dimensions,
        "covered_dimensions": covered_dimensions,
        "missing_dimensions": missing_dimensions,
        "dimension_coverage_percentage": dimension_coverage,
        "dimension_evidence": dimension_evidence,
        "coverage_note": (
            "Coverage is based on matching terms in extracted "
            "webpage content. It does not guarantee complete "
            "or semantically correct coverage."
        )
    }
