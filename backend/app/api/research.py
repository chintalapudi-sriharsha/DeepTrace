
from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field

from backend.app.services.research_service import conduct_research
from backend.app.services.search_service import search_web
from backend.app.services.pdf_service import generate_pdf_report

from backend.app.database.history_service import (
    save_research,
    get_research_history,
    get_research_by_id,
    delete_research,
    save_report,
    get_saved_reports,
    get_saved_report_by_id,
    delete_saved_report,
)

router = APIRouter()


class ResearchRequest(BaseModel):
    question: str = Field(min_length=5, max_length=500)
    max_sources: int = Field(default=5, ge=1, le=20)


@router.post("/research")
def start_research(request: ResearchRequest):
    try:
        result = conduct_research(
            request.question,
            request.max_sources
        )

        # Automatically save completed research
        research_id = save_research(
            request.question,
            result
        )

        result["research_id"] = research_id

        return result

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"Research failed: {str(error)}"
        )


@router.get("/search")
def research_search(query: str, max_results: int = 5):
    try:
        results = search_web(query, max_results)

        return {
            "query": query,
            "total_results": len(results),
            "results": results
        }

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"Web search failed: {str(error)}"
        )


@router.post("/research/pdf")
def download_research_pdf(request: ResearchRequest):
    try:
        result = conduct_research(
            request.question,
            request.max_sources
        )

        report = result.get("research_report")

        if not report:
            raise HTTPException(
                status_code=500,
                detail="Research report could not be generated."
            )

        pdf_bytes = generate_pdf_report(report)

        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={
                "Content-Disposition":
                    'attachment; filename="DeepTrace_Report.pdf"'
            }
        )

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"PDF generation failed: {str(error)}"
        )


# Research history
@router.get("/history")
def research_history():
    return {
        "total": len(get_research_history()),
        "history": get_research_history()
    }


@router.get("/history/{research_id}")
def research_details(research_id: str):
    record = get_research_by_id(research_id)

    if not record:
        raise HTTPException(
            status_code=404,
            detail="Research record not found."
        )

    return record


@router.delete("/history/{research_id}")
def remove_research(research_id: str):
    if not delete_research(research_id):
        raise HTTPException(
            status_code=404,
            detail="Research record not found."
        )

    return {"message": "Research history deleted."}


# Saved reports
@router.post("/reports/save/{research_id}")
def create_saved_report(research_id: str):
    report_id = save_report(research_id)

    if not report_id:
        raise HTTPException(
            status_code=404,
            detail="Research record not found."
        )

    return {
        "message": "Report saved successfully.",
        "report_id": report_id
    }


@router.get("/reports")
def list_saved_reports():
    reports = get_saved_reports()

    return {
        "total": len(reports),
        "reports": reports
    }


@router.get("/reports/{report_id}")
def saved_report_details(report_id: str):
    report = get_saved_report_by_id(report_id)

    if not report:
        raise HTTPException(
            status_code=404,
            detail="Saved report not found."
        )

    return report


@router.delete("/reports/{report_id}")
def remove_saved_report(report_id: str):
    if not delete_saved_report(report_id):
        raise HTTPException(
            status_code=404,
            detail="Saved report not found."
        )

    return {"message": "Saved report deleted."}
