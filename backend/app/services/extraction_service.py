
import trafilatura
import pymupdf
import requests
from urllib.parse import urlparse


def extract_webpage(url: str):

    try:
        # Check whether the URL points to a PDF.
        if urlparse(url).path.lower().endswith(".pdf"):
            return extract_pdf(url)

        downloaded = trafilatura.fetch_url(url)

        if not downloaded:
            return {
                "url": url,
                "content": "",
                "status": "download_failed"
            }

        content = trafilatura.extract(
            downloaded,
            include_comments=False,
            include_tables=True
        )

        if not content:
            return {
                "url": url,
                "content": "",
                "status": "extraction_failed"
            }

        return {
            "url": url,
            "content": content[:10000],
            "status": "success"
        }

    except Exception as error:
        return {
            "url": url,
            "content": "",
            "status": "error",
            "message": str(error)
        }


def extract_pdf(url: str):

    try:
        response = requests.get(
            url,
            timeout=30,
            headers={
                "User-Agent": "Mozilla/5.0 DeepTrace Research Tool"
            }
        )

        response.raise_for_status()

        pdf_bytes = response.content

        if not pdf_bytes.startswith(b"%PDF"):
            return {
                "url": url,
                "content": "",
                "status": "invalid_pdf"
            }

        document = pymupdf.open(
        stream=pdf_bytes,
        filetype="pdf"
        )

        extracted_pages = []

        for page in document:
            extracted_pages.append(page.get_text())

        content = "\n".join(extracted_pages).strip()

        document.close()

        if not content:
            return {
                "url": url,
                "content": "",
                "status": "extraction_failed"
            }

        return {
            "url": url,
            "content": content[:10000],
            "status": "success"
        }

    except Exception as error:
        return {
            "url": url,
            "content": "",
            "status": "error",
            "message": str(error)
        }
