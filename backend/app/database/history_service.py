
from datetime import datetime, timezone
from bson import ObjectId

from backend.app.database.mongodb import db


history_collection = db["research_history"]
saved_reports_collection = db["saved_reports"]


def save_research(question: str, result: dict):
    document = {
        "question": question,
        "result": result,
        "created_at": datetime.now(timezone.utc),
    }

    inserted = history_collection.insert_one(document)

    return str(inserted.inserted_id)


def get_research_history(limit: int = 50):
    records = history_collection.find().sort(
        "created_at", -1
    ).limit(limit)

    history = []

    for record in records:
        history.append({
            "id": str(record["_id"]),
            "question": record["question"],
            "created_at": record["created_at"].isoformat(),
            "total_sources": record["result"].get(
                "total_sources", 0
            ),
            "successfully_extracted": record["result"].get(
                "successfully_extracted", 0
            ),
        })

    return history


def get_research_by_id(research_id: str):
    if not ObjectId.is_valid(research_id):
        return None

    record = history_collection.find_one({
        "_id": ObjectId(research_id)
    })

    if not record:
        return None

    return {
        "id": str(record["_id"]),
        "question": record["question"],
        "created_at": record["created_at"].isoformat(),
        "result": record["result"],
    }


def delete_research(research_id: str):
    if not ObjectId.is_valid(research_id):
        return False

    result = history_collection.delete_one({
        "_id": ObjectId(research_id)
    })

    return result.deleted_count > 0


def save_report(research_id: str):
    if not ObjectId.is_valid(research_id):
        return None

    research = history_collection.find_one({
        "_id": ObjectId(research_id)
    })

    if not research:
        return None

    existing = saved_reports_collection.find_one({
        "research_id": research_id
    })

    if existing:
        return str(existing["_id"])

    document = {
        "research_id": research_id,
        "question": research["question"],
        "result": research["result"],
        "created_at": datetime.now(timezone.utc),
    }

    inserted = saved_reports_collection.insert_one(document)

    return str(inserted.inserted_id)


def get_saved_reports(limit: int = 50):
    records = saved_reports_collection.find().sort(
        "created_at", -1
    ).limit(limit)

    reports = []

    for record in records:
        reports.append({
            "id": str(record["_id"]),
            "research_id": record["research_id"],
            "question": record["question"],
            "created_at": record["created_at"].isoformat(),
        })

    return reports


def get_saved_report_by_id(report_id: str):
    if not ObjectId.is_valid(report_id):
        return None

    record = saved_reports_collection.find_one({
        "_id": ObjectId(report_id)
    })

    if not record:
        return None

    return {
        "id": str(record["_id"]),
        "research_id": record["research_id"],
        "question": record["question"],
        "created_at": record["created_at"].isoformat(),
        "result": record["result"],
    }


def delete_saved_report(report_id: str):
    if not ObjectId.is_valid(report_id):
        return False

    result = saved_reports_collection.delete_one({
        "_id": ObjectId(report_id)
    })

    return result.deleted_count > 0
