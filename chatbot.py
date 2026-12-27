#!/usr/bin/env python3
"""Customer-support chatbot demo for a small business / freelancer.

Honest scope: this is a rule-based intent-matching demo (no external AI API,
no API key needed). It shows the conversation design, intent routing,
fallback handling and lead capture that a client chatbot needs. The
`reply()` function can later be swapped for an LLM API call without
changing the surrounding app.

Run:
    python3 chatbot.py          # interactive chat (type 'quit' to exit)
    python3 chatbot.py --demo   # scripted demo conversation
"""
from __future__ import annotations

import re
import sys

BUSINESS = {
    "name": "Sagar G Badiger — Freelance Services",
    "services": "Excel/Google Sheets data cleaning, Kannada/Hindi/English translation, "
                "YouTube scripts, SEO blogs, social media content and virtual assistance",
    "starting_price": "₹500",
    "hours": "9 AM – 9 PM IST, Monday to Saturday",
    "delivery": "Most small tasks are delivered in 1–2 days; exact time is confirmed before starting",
    "contact": "Please share your name, task details and deadline here, and I will reply with a quote",
}

# (intent, keywords, reply template)
INTENTS: list[tuple[str, tuple[str, ...], str]] = [
    ("greeting", ("hello", "hi", "hey", "namaste", "namaskara"),
     "Hello! Welcome to {name}. Ask me about services, price, delivery time, or type 'quote' to start."),
    ("services", ("service", "services", "what do you do", "offer", "kaam"),
     "I offer: {services}."),
    ("price", ("price", "cost", "charge", "rate", "how much", "fees"),
     "Small tasks start at {starting_price}. Final price depends on size and deadline — "
     "share your task and I will give an exact quote before starting. No hidden charges."),
    ("delivery", ("delivery", "how long", "deadline", "time", "days", "urgent"),
     "{delivery}."),
    ("hours", ("hours", "open", "timing", "when", "available"),
     "Working hours: {hours}."),
    ("quote", ("quote", "order", "hire", "start", "book", "project"),
     "{contact}."),
    ("thanks", ("thank", "thanks", "dhanyavaada", "shukriya"),
     "You're welcome! Anything else I can help with?"),
    ("bye", ("bye", "goodbye", "see you"),
     "Goodbye! Feel free to message anytime during working hours."),
]

FALLBACK = ("Sorry, I didn't understand that. I can help with: services, price, "
            "delivery time, working hours, or getting a quote. "
            "For anything else, please leave your question and contact details.")


def detect_intent(message: str) -> str:
    text = " " + re.sub(r"[^a-z\s]", " ", message.lower()) + " "
    best_intent, best_score = "fallback", 0
    for intent, keywords, _ in INTENTS:
        score = sum(1 for kw in keywords if f" {kw}" in text or kw in text)
        if score > best_score:
            best_intent, best_score = intent, score
    return best_intent


def reply(message: str) -> str:
    """Return the chatbot's reply for one user message."""
    if not message or not message.strip():
        return "Please type your question — for example: 'What services do you offer?'"
    intent = detect_intent(message)
    for name, _, template in INTENTS:
        if name == intent:
            return template.format(**BUSINESS)
    return FALLBACK


DEMO = ["Hello", "What services do you offer?", "How much do you charge?",
        "How long will delivery take?", "I want a quote for my project", "Thank you"]


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if "--demo" in argv:
        for msg in DEMO:
            print(f"You: {msg}\nBot: {reply(msg)}\n")
        return 0
    print(f"{BUSINESS['name']} chatbot demo. Type 'quit' to exit.")
    while True:
        try:
            msg = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if msg.lower() in {"quit", "exit"}:
            print("Bot:", reply("bye"))
            return 0
        print("Bot:", reply(msg))


if __name__ == "__main__":
    raise SystemExit(main())
