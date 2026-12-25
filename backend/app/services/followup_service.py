
def generate_followup_queries(
    question: str,
    missing_information: dict
):
    missing_dimensions = missing_information.get(
        "missing_dimensions", []
    )

    followup_queries = []

    for dimension in missing_dimensions:
        query = f"{question} {dimension}"
        followup_queries.append(query)

    return followup_queries[:5]
