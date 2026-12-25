
from ddgs import DDGS
from urllib.parse import urlparse

SEARCH_BACKENDS = [
    "auto",
    "bing",
    "duckduckgo",
    "brave"
]


def search_web(query: str, max_results: int = 5):

    for backend in SEARCH_BACKENDS:

        try:
            print(f"Trying search provider: {backend}")

            with DDGS(timeout=10) as ddgs:
                results = ddgs.text(
                    query,
                    max_results=max_results,
                    backend=backend
                )

            search_results = []
            seen_urls = set()

            for item in results or []:

                url = item.get("href") or item.get("url", "")

                parsed = urlparse(url)

                if parsed.scheme not in ("http", "https"):
                    continue

                if not parsed.netloc:
                    continue

                if url in seen_urls:
                    continue

                seen_urls.add(url)

                search_results.append({
                    "title": item.get("title", ""),
                    "url": url,
                    "snippet": item.get("body", "")
                })

            if search_results:
                print(
                    f"SUCCESS: {backend} returned "
                    f"{len(search_results)} results"
                )

                return search_results[:max_results]

            print(f"{backend}: No results")

        except Exception as error:
            print(f"{backend} failed: {error}")

    print("SEARCH FAILED: All providers unavailable.")

    return []
