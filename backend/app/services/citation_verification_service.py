
from urllib.parse import urlparse
import re



def normalize_text(text: str) -> str:
    text = text.lower()

    # Ignore bullet markers at the beginning of lines.
    text = re.sub(
        r"(?m)^\s*(?:[-*•]\s*|\d+[.)]\s*)",
        "",
        text
    )

    # Normalize whitespace.
    text = re.sub(r"\s+", " ", text)

    return text.strip()



def is_valid_url(url: str) -> bool:
    try:
        parsed = urlparse(url)

        return (
            parsed.scheme in ("http", "https")
            and bool(parsed.netloc)
        )

    except Exception:
        return False


def verify_citations(claim_results: dict, sources: list):

    claims = claim_results.get("claims", [])

    source_lookup = {
        source.get("url", "").strip(): source
        for source in sources
        if source.get("url")
    }

    verified_citations = []
    unverified_citations = []

    for claim in claims:

        title = claim.get("source_title", "")
        url = claim.get("source_url", "").strip()
        evidence = claim.get("evidence", "")

        source = source_lookup.get(url)

        reasons = []

        if not title.strip():
            reasons.append("Missing source title")

        if not is_valid_url(url):
            reasons.append("Invalid or missing source URL")

        if not evidence.strip():
            reasons.append("Missing evidence statement")

        if not source:
            reasons.append("Source not found in collected sources")

        elif evidence.strip():

            source_content = normalize_text(
                source.get("content", "")
            )

            evidence_text = normalize_text(evidence)

            if evidence_text not in source_content:
                reasons.append(
                    "Evidence statement not found in source content"
                )

        result = {
            "claim": claim.get("claim", ""),
            "source_title": title,
            "source_url": url,
            "evidence": evidence,
            "citation_valid": len(reasons) == 0,
            "verification_issues": reasons
        }

        if reasons:
            unverified_citations.append(result)
        else:
            verified_citations.append(result)

    return {
        "total_citations_checked": len(claims),
        "verified_citations": len(verified_citations),
        "unverified_citations": len(unverified_citations),
        "verification_results": (
            verified_citations + unverified_citations
        ),
        "method": "Rule-based citation and evidence matching",
        "note": (
            "This checks source references and evidence text matching. "
            "It does not verify whether a claim is factually true."
        )
    }
