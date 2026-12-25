
def generate_research_report(
    question: str,
    sources: list,
    missing_information: dict,
    contradictions: dict,
    claim_results: dict,
    citation_verification: dict
):
    successful_sources = [
        source for source in sources
        if source.get("extraction_status") == "success"
    ]

    # Prepare source references
    references = []

    for index, source in enumerate(successful_sources, start=1):
        references.append({
            "reference_id": index,
            "title": source.get("title", "Untitled source"),
            "url": source.get("url", ""),
            "quality_score": source.get("quality_score", 0)
        })

    # Match claim URLs to reference numbers
    reference_numbers = {
        source["url"]: source["reference_id"]
        for source in references
    }

    candidate_findings = []

    for claim in claim_results.get("claims", [])[:10]:
        url = claim.get("source_url", "")

        candidate_findings.append({
            "finding": claim.get("claim", ""),
            "evidence": claim.get("evidence", ""),
            "source_title": claim.get("source_title", ""),
            "source_url": url,
            "reference_id": reference_numbers.get(url),
            "verification_status": (
                "passed"
                if any(
                    item.get("claim") == claim.get("claim")
                    and item.get("citation_valid")
                    for item in citation_verification.get(
                        "verification_results", []
                    )
                )
                else "not_verified"
            )
        })

    # Build a cautious executive summary
    summary = (
        f'The research process collected {len(sources)} sources. '
        f'{len(successful_sources)} sources were successfully extracted. '
        f'The system identified '
        f'{claim_results.get("total_claims", 0)} candidate claims '
        f'and checked '
        f'{citation_verification.get("total_citations_checked", 0)} '
        f'citations. This summary describes the collected material '
        f'and does not establish that every claim is factually correct.'
    )

    missing_dimensions = missing_information.get(
        "missing_dimensions", []
    )

    limitations = [
        "The report is based on the webpages successfully extracted.",
        "Some websites may block or prevent content extraction.",
        "Candidate findings are identified using rule-based methods.",
        "Citation checks do not establish factual accuracy.",
        "Potential contradictions are not independently confirmed.",
        "Keyword coverage does not guarantee complete research."
    ]

    if missing_dimensions:
        limitations.append(
            "The following requested dimensions remain missing: "
            + ", ".join(missing_dimensions)
        )

    report = {
        "title": "DeepTrace Research Report",
        "research_question": question,
        "executive_summary": summary,
        "collection_statistics": {
            "total_sources": len(sources),
            "successfully_extracted": len(successful_sources),
            "failed_extractions": len(sources) - len(successful_sources)
        },
        "key_findings": candidate_findings,
        "missing_information": missing_information,
        "potential_contradictions": contradictions,
        "citation_verification": citation_verification,
        "references": references,
        "limitations": limitations,
        "report_status": "generated"
    }

    return report
