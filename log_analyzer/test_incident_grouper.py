
import unittest

from log_analyzer.incident_grouper import group_incidents


class TestIncidentGrouper(unittest.TestCase):

    def test_groups_repeated_error_messages(self):
        logs = [
            {"level": "ERROR", "message": "Database failed", "timestamp": "10:00"},
            {"level": "ERROR", "message": "Database failed", "timestamp": "10:05"},
        ]

        incidents = group_incidents(logs)

        self.assertEqual(len(incidents), 1)
        self.assertEqual(incidents[0]["count"], 2)
        self.assertEqual(incidents[0]["message"], "Database failed")

    def test_keeps_different_messages_separate(self):
        logs = [
            {"level": "ERROR", "message": "Database failed"},
            {"level": "ERROR", "message": "API timeout"},
        ]

        incidents = group_incidents(logs)

        self.assertEqual(len(incidents), 2)

    def test_ignores_non_error_logs(self):
        logs = [
            {"level": "INFO", "message": "Application started"},
            {"level": "WARNING", "message": "High memory usage"},
        ]

        self.assertEqual(group_incidents(logs), [])

    def test_preserves_timestamps_and_entries(self):
        logs = [
            {"level": "ERROR", "message": "Database failed", "timestamp": "10:00"},
            {"level": "ERROR", "message": "Database failed", "timestamp": "10:05"},
        ]

        incident = group_incidents(logs)[0]

        self.assertEqual(
            incident["timestamps"],
            ["10:00", "10:05"],
        )
        self.assertEqual(incident["entries"], logs)

    def test_critical_severity_takes_priority(self):
        logs = [
            {"level": "ERROR", "message": "Database failed"},
            {"level": "CRITICAL", "message": "Database failed"},
        ]

        incident = group_incidents(logs)[0]

        self.assertEqual(incident["severity"], "CRITICAL")

    def test_sorts_incidents_by_occurrence_count(self):
        logs = [
            {"level": "ERROR", "message": "API timeout"},
            {"level": "ERROR", "message": "Database failed"},
            {"level": "ERROR", "message": "Database failed"},
        ]

        incidents = group_incidents(logs)

        self.assertEqual(
            incidents[0]["message"],
            "Database failed",
        )


if __name__ == "__main__":
    unittest.main()
