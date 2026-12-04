import csv


def summarize(path):
    """Summarize attendance records from a CSV file."""
    summaries = {}
    seen = set()

    with open(path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        required_columns = {"student_id", "date", "status"}
        if reader.fieldnames is None or not required_columns.issubset(reader.fieldnames):
            raise ValueError("CSV must contain student_id, date, and status columns")

        for row in reader:
            student_id = row["student_id"]
            date = row["date"]
            status = row["status"]

            if status not in {"present", "absent", "excused"}:
                raise ValueError(f"Unknown attendance status: {status}")

            key = (student_id, date)
            if key in seen:
                raise ValueError(f"Duplicate attendance row for {student_id} on {date}")
            seen.add(key)

            if student_id not in summaries:
                summaries[student_id] = {"counted": 0, "attended": 0}

            if status != "excused":
                summaries[student_id]["counted"] += 1
                if status == "present":
                    summaries[student_id]["attended"] += 1

    if not summaries:
        raise ValueError("CSV file is empty")

    for summary in summaries.values():
        counted = summary["counted"]
        attended = summary["attended"]
        if counted == 0:
            summary["percent"] = None
            summary["low"] = False
        else:
            percentage = attended / counted * 100
            summary["percent"] = round(percentage, 1)
            summary["low"] = percentage < 75

    return summaries
