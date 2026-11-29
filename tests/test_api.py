
import unittest

from fastapi.testclient import TestClient

from app.main import app


class TestAegisAIAPI(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def test_health_endpoint(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_analyze_endpoint_groups_incidents(self):
        payload = {
            "log_text": (
                "2026-11-29 10:00:00 INFO : Application started\n"
                "2026-11-29 10:01:00 ERROR : Database connection failed\n"
                "2026-11-29 10:02:00 INFO : Retrying database connection\n"
                "2026-11-29 10:03:00 ERROR : Database connection failed\n"
                "2026-11-29 10:04:00 CRITICAL : Payment service unavailable"
            )
        }

        response = self.client.post("/analyze", json=payload)

        self.assertEqual(response.status_code, 200)

        result = response.json()

        self.assertEqual(result["total_entries"], 5)
        self.assertEqual(result["error_count"], 3)
        self.assertEqual(len(result["incidents"]), 2)

        self.assertEqual(result["incidents"][0]["count"], 2)
        self.assertEqual(result["incidents"][0]["severity"], "ERROR")

        self.assertEqual(result["incidents"][1]["severity"], "CRITICAL")
    def test_analyze_endpoint_returns_chronological_timeline(self):
        payload = {
            "log_text": (
                "2026-11-29 10:03:00 ERROR : Third event\n"
                "2026-11-29 10:01:00 INFO : First event\n"
                "2026-11-29 10:02:00 WARNING : Second event"
            )
        }

        response = self.client.post("/analyze", json=payload)

        self.assertEqual(response.status_code, 200)

        result = response.json()

        self.assertEqual(
            [log["message"] for log in result["timeline"]],
            ["First event", "Second event", "Third event"],
        )

        self.assertEqual(result["total_entries"], 3)
    def test_analyze_rejects_empty_input(self):
        response = self.client.post(
            "/analyze",
            json={"log_text": "   "},
        )

        self.assertEqual(response.status_code, 422)

    def test_analyze_rejects_invalid_log_content(self):
        response = self.client.post(
            "/analyze",
            json={"log_text": "This is not a valid log entry"},
        )

        self.assertEqual(response.status_code, 422)

    def test_analyze_handles_logs_without_errors(self):
        response = self.client.post(
            "/analyze",
            json={
                "log_text": (
                    "2026-11-29 10:00:00 INFO : Application started\n"
                    "2026-11-29 10:01:00 WARNING : High memory usage"
                )
            },
        )

        self.assertEqual(response.status_code, 200)

        result = response.json()

        self.assertEqual(result["total_entries"], 2)
        self.assertEqual(result["error_count"], 0)
        self.assertEqual(result["incidents"], [])


if __name__ == "__main__":
    unittest.main()
