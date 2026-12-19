"""Teszt hívás a Nebius Token Factory API-ra egy Nemotron modellel.

A kulcsot az LLM_CHATBOT_20261219 Codespaces secretből olvassa.
"""
import os
import sys

from openai import OpenAI

API_KEY_VAR = "LLM_CHATBOT_20261219"
BASE_URLS = [
    "https://api.tokenfactory.nebius.com/v1/",
    "https://api.studio.nebius.com/v1/",
]

api_key = os.environ.get(API_KEY_VAR)
if not api_key:
    sys.exit(f"Hiba: a {API_KEY_VAR} környezeti változó nem létezik. "
             "Indítsd újra a codespace-t.")

client = None
models = []
for url in BASE_URLS:
    try:
        candidate = OpenAI(base_url=url, api_key=api_key)
        models = [m.id for m in candidate.models.list()]
        client = candidate
        print(f"Kapcsolódva: {url}")
        break
    except Exception as e:
        print(f"Nem sikerült ({url}): {type(e).__name__}: {e}")

if client is None:
    sys.exit("Egyik base URL-lel sem sikerült kapcsolódni.")

nemotron = [m for m in models if "nemotron" in m.lower()]
print("Elérhető Nemotron modellek:", *nemotron or ["(nincs)"], sep="\n  ")
if not nemotron:
    sys.exit("Nincs Nemotron modell a listában.")

model = nemotron[0]
print(f"\nHívás ezzel a modellel: {model}\n")
response = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": "Szia! Mutatkozz be egy mondatban magyarul."}],
    max_tokens=2000,
)
print("Válasz:", response.choices[0].message.content)
print("Tokenek:", response.usage)
