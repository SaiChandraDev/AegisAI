import unittest

from log_analyzer.timeline import reconstruct_timeline


class TestIncidentTimeline(unittest.TestCase):

    def test_sorts_logs_chronologically(self):
        logs = [
            {"timestamp": "2026-11-29T10:03:00", "message": "Third"},
            {"timestamp": "2026-11-29T10:01:00", "message": "First"},
            {"timestamp": "2026-11-29T10:02:00", "message": "Second"},
        ]

        timeline = reconstruct_timeline(logs)

        self.assertEqual(
            [log["message"] for log in timeline],
            ["First", "Second", "Third"],
        )

    def test_preserves_order_for_equal_timestamps(self):
        logs = [
            {"timestamp": "2026-11-29T10:01:00", "message": "First"},
            {"timestamp": "2026-11-29T10:01:00", "message": "Second"},
        ]

        timeline = reconstruct_timeline(logs)

        self.assertEqual(
            [log["message"] for log in timeline],
            ["First", "Second"],
        )

    def test_retains_logs_without_timestamps(self):
        logs = [
            {"timestamp": None, "message": "No timestamp"},
            {"timestamp": "2026-11-29T10:01:00", "message": "Timestamped"},
        ]

        timeline = reconstruct_timeline(logs)

        self.assertEqual(
            [log["message"] for log in timeline],
            ["Timestamped", "No timestamp"],
        )

    def test_retains_logs_with_invalid_timestamps(self):
        logs = [
            {"timestamp": "invalid-date", "message": "Invalid"},
            {"timestamp": "2026-11-29T10:01:00", "message": "Valid"},
        ]

        timeline = reconstruct_timeline(logs)

        self.assertEqual(
            [log["message"] for log in timeline],
            ["Valid", "Invalid"],
        )

    def test_does_not_modify_original_logs(self):
        logs = [
            {"timestamp": "2026-11-29T10:02:00", "message": "Second"},
            {"timestamp": "2026-11-29T10:01:00", "message": "First"},
        ]

        original_logs = [log.copy() for log in logs]

        reconstruct_timeline(logs)

        self.assertEqual(logs, original_logs)

    def test_handles_empty_logs(self):
        self.assertEqual(reconstruct_timeline([]), [])


if __name__ == "__main__":
    unittest.main()
