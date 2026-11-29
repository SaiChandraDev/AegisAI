from collections import defaultdict


def group_incidents(logs):
    """
    Group ERROR and CRITICAL log entries by exact message.
    Preserve original entries, timestamps, and severity.
    """
    grouped = defaultdict(list)

    for log in logs:
        level = log.get("level", "").upper()

        if level not in {"ERROR", "CRITICAL"}:
            continue

        message = log.get("message", "").strip()

        if message:
            grouped[message].append(log)

    incidents = []

    for message, entries in grouped.items():
        severity = (
            "CRITICAL"
            if any(
                entry["level"].upper() == "CRITICAL"
                for entry in entries
            )
            else "ERROR"
        )

        incidents.append({
            "message": message,
            "count": len(entries),
            "severity": severity,
            "timestamps": [
                entry.get("timestamp") for entry in entries
            ],
            "entries": entries,
        })

    incidents.sort(
        key=lambda incident: (
            -incident["count"],
            incident["message"],
        )
    )

    return incidents