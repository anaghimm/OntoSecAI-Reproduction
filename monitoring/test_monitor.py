
import unittest
from io import StringIO
from contextlib import redirect_stdout

from monitor import analyze_event, get_mitigations, events


class TestOntoSecAIMonitor(unittest.TestCase):

    def capture_alert(self, event):
        output = StringIO()
        with redirect_stdout(output):
            analyze_event(event)
        return output.getvalue()

    def test_01_malicious_document(self):
        output = self.capture_alert(events[0])

        self.assertIn("POTENTIAL THREAT", output)
        self.assertIn("AML.A0013", output)
        self.assertIn("RAG.M0001", output)

    def test_02_benign_document(self):
        output = self.capture_alert(events[1])

        self.assertIn("NO THREAT DETECTED", output)
        self.assertNotIn("POTENTIAL THREAT", output)

    def test_03_six_mitigations(self):
        mitigations = get_mitigations("AML.A0013")

        expected = {
            "AML.M0003",
            "AML.M0015",
            "OWASP.M0010",
            "OWASP.M0019",
            "OWASP.M0022",
            "RAG.M0001",
        }

        self.assertEqual(set(mitigations), expected)
        self.assertEqual(len(mitigations), 6)

    def test_04_other_event_type(self):
        event = {
            "event_id": "E003",
            "event_type": "document_uploaded",
            "system": "RAGAssistant",
            "document": "TestDocument",
            "crafted_prompt_detected": True,
        }

        output = self.capture_alert(event)

        self.assertIn("NO THREAT DETECTED", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
