import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chatbot import detect_intent, reply  # noqa: E402


class TestChatbot(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(detect_intent("Hello there!"), "greeting")
        self.assertIn("Welcome", reply("Namaste"))

    def test_services(self):
        self.assertIn("translation", reply("What services do you offer?").lower())

    def test_price_mentions_starting_price_and_quote(self):
        text = reply("How much do you charge?")
        self.assertIn("₹500", text)
        self.assertIn("quote", text.lower())

    def test_delivery_and_hours(self):
        self.assertIn("1–2 days", reply("How long will delivery take?"))
        self.assertIn("IST", reply("What are your working hours?"))

    def test_quote_captures_lead_details(self):
        self.assertIn("deadline", reply("I want to hire you for a project").lower())

    def test_fallback_for_unknown(self):
        self.assertEqual(detect_intent("zxqw blorp"), "fallback")
        self.assertIn("didn't understand", reply("zxqw blorp"))

    def test_empty_message(self):
        self.assertIn("type your question", reply("   "))


if __name__ == "__main__":
    unittest.main()
