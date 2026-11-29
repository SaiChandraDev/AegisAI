from datetime import datetime


def reconstruct_timeline(logs):
    """
    Reconstruct a chronological timeline from parsed log entries.

    Entries with valid timestamps appear first in chronological order.
    Entries with missing or invalid timestamps are retained at the end,
    preserving their original relative order.
    Equal timestamps retain their original relative order.
    """

    timestamped = []
    untimestamped = []

    for index, log in enumerate(logs):
        timestamp = log.get("timestamp")

        if not timestamp:
            untimestamped.append((index, log))
            continue

        try:
            parsed_timestamp = datetime.fromisoformat(timestamp)
        except (ValueError, TypeError):
            untimestamped.append((index, log))
            continue

        timestamped.append((parsed_timestamp, index, log))

    timestamped.sort(key=lambda item: item[0])

    timeline = [
        log for _, _, log in timestamped
    ]

    timeline.extend(
        log for _, log in untimestamped
    )

    return timeline
