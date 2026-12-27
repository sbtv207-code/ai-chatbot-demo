# AI Chatbot Demo (Python)

A customer-support chatbot demo for a freelancer / small business: it answers
common questions about services, pricing, delivery time and working hours,
and guides visitors to request a quote.

> Portfolio demonstration. This demo uses rule-based intent matching — no
> external AI API or API key required. The `reply()` function is designed so
> it can be swapped for an LLM API (e.g. ChatGPT/Claude) for a client build.

## Run it

```bash
python3 chatbot.py          # interactive chat, type 'quit' to exit
python3 chatbot.py --demo   # scripted demo conversation
```

Demo excerpt:

```
You: How much do you charge?
Bot: Small tasks start at ₹500. Final price depends on size and deadline —
     share your task and I will give an exact quote before starting.
```

## How it works

- Intent detection: keyword scoring over 8 intents
  (greeting, services, price, delivery, hours, quote, thanks, bye)
- Business facts kept in one `BUSINESS` config dict — easy to rebrand
- Safe fallback that lists what the bot can help with instead of guessing
- Handles empty input and mixed English/Hindi/Kannada greetings
  (`namaste`, `namaskara`, `dhanyavaada`, `shukriya`)

## Tests

```bash
python3 -m unittest discover -s tests -v
```

7 tests cover intent detection, pricing/delivery/hours answers, lead
capture, fallback and empty input.

## Client build options

- Connect a real LLM API for open-ended questions (with cost controls)
- Embed on a website, WhatsApp or Telegram
- Lead capture to Google Sheets / email, appointment booking
- Kannada/Hindi/English multilingual replies

## Tech

Python 3 (standard library only)
