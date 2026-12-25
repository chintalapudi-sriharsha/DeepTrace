from urllib.parse import urlparse, urlunparse


def normalize_url(url: str) -> str:
    try:
        parsed = urlparse(url)

        return urlunparse((
            parsed.scheme.lower(),
            parsed.netloc.lower(),
            parsed.path.rstrip("/"),
            "",
            "",
            ""
        ))

    except Exception:
        return url


def remove_duplicates(sources: list) -> list:

    unique_sources = []
    seen_urls = set()

    for source in sources:

        url = source.get("url", "")

        normalized_url = normalize_url(url)

        if not normalized_url:
            continue

        if normalized_url not in seen_urls:

            seen_urls.add(normalized_url)
            unique_sources.append(source)

    return unique_sources