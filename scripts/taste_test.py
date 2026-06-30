"""
Score the night's broth using OpenAI vision.

Snap a photo of the pot mid-simmer, drop in a few tasting notes, get a
1–10 score plus suggestions ("needs more leek", "Pippin has been at the salt
again", etc.).
"""

from __future__ import annotations

import base64
import pathlib
import sys

from openai import OpenAI

from integrations import OPENAI_API_KEY

PROMPT = (
    "You are a wizened head chef in the Shire. Look at the broth photo and "
    "the cook's notes. Score the broth 1-10 on balance, depth, and seasoning. "
    "Be terse. Be kind, but firm."
)


def score(photo: pathlib.Path, notes: str) -> str:
    client = OpenAI(api_key=OPENAI_API_KEY)
    img_b64 = base64.b64encode(photo.read_bytes()).decode()
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": PROMPT},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": notes},
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"},
                    },
                ],
            },
        ],
    )
    return resp.choices[0].message.content or ""


if __name__ == "__main__":
    print(score(pathlib.Path(sys.argv[1]), sys.argv[2]))
