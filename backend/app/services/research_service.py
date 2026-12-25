
from backend.app.services.search_service import search_web
from backend.app.services.extraction_service import extract_webpage
from backend.app.services.deduplication_service import remove_duplicates
from backend.app.services.source_quality_service import score_sources
from backend.app.services.missing_info_service import detect_missing_information
from backend.app.services.followup_service import generate_followup_queries
from backend.app.services.contradiction_service import detect_contradictions
from backend.app.services.claim_extraction_service import extract_claims
from backend.app.services.citation_verification_service import verify_citations
from backend.app.services.report_service import generate_research_report
from fastapi.responses import Response

from backend.app.services.pdf_service import generate_pdf_report

def conduct_research(question: str, max_sources: int = 5):

    # STEP 1: Original web search
    search_results = search_web(question, max_sources)
    unique_results = remove_duplicates(search_results)

    # STEP 2: Extract original webpages
    extracted_sources = []

    for result in unique_results:
        webpage = extract_webpage(result["url"])

        extracted_sources.append({
            "title": result["title"],
            "url": result["url"],
            "snippet": result["snippet"],
            "content": webpage["content"],
            "extraction_status": webpage["status"],
            "content_length": len(webpage["content"])
        })

    # STEP 3: Initial source scoring
    scored_sources = score_sources(question, extracted_sources)

    # STEP 4: Detect initially missing information
    initial_missing_information = detect_missing_information(
        question,
        scored_sources
    )

    # STEP 5: Generate follow-up queries
    followup_queries = generate_followup_queries(
        question,
        initial_missing_information
    )

    # STEP 6: Search for missing dimensions
    additional_sources = []

    for followup_query in followup_queries:
        try:
            extra_results = search_web(followup_query, 2)
            additional_sources.extend(extra_results)
        except Exception as error:
            print(f"Follow-up search failed: {error}")

    # STEP 7: Remove duplicate search results
    all_search_results = remove_duplicates(
        unique_results + additional_sources
    )

    original_urls = {
        source["url"] for source in unique_results
    }

    # STEP 8: Extract follow-up webpages
    followup_extracted_sources = []

    for result in all_search_results:

        if result["url"] in original_urls:
            continue

        webpage = extract_webpage(result["url"])

        followup_extracted_sources.append({
            "title": result["title"],
            "url": result["url"],
            "snippet": result["snippet"],
            "content": webpage["content"],
            "extraction_status": webpage["status"],
            "content_length": len(webpage["content"])
        })

    # STEP 9: Combine all sources
    all_sources = (
        extracted_sources + followup_extracted_sources
    )

    # STEP 10: Calculate final source statistics
    successful = sum(
        source["extraction_status"] == "success"
        for source in all_sources
    )

    failed = len(all_sources) - successful

    # STEP 11: Score all collected sources
    final_scored_sources = score_sources(
        question,
        all_sources
    )

    # STEP 12: Recheck missing information
    final_missing_information = detect_missing_information(
        question,
        final_scored_sources
    )
    # STEP 13: Detect potential contradictions

    contradiction_results = detect_contradictions(      
    final_scored_sources
    )
    # STEP 14: Extract claims and supporting evidence
    claim_results = extract_claims(final_scored_sources)
    # STEP 15: Verify claim citations
    citation_results = verify_citations(
    claim_results,
    final_scored_sources
    )
        # STEP 16: Generate the research report
    report_results = generate_research_report(
    question=question,
    sources=final_scored_sources,
    missing_information=final_missing_information,
    contradictions=contradiction_results,
    claim_results=claim_results,
    citation_verification=citation_results
    )

    # STEP 13: Return final research response
    return {
        "question": question,
        "total_sources": len(final_scored_sources),
        "successfully_extracted": successful,
        "failed_extractions": failed,
        "sources": final_scored_sources,
        "analysis": None,
        "initial_missing_information": initial_missing_information,
        "missing_information": final_missing_information,
        "followup_queries": followup_queries,
        "followup_sources_added": len(followup_extracted_sources),
        "contradictions": contradiction_results,
        "claim_evidence": claim_results,
        "citation_verification": citation_results,
        "research_report": report_results,
        "status": "sources_collected"
    }
