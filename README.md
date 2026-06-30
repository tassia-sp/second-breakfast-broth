# 🍳 Second Breakfast Broth

> _"What about second breakfast?" — Peregrin Took, 3018 T.A._

A little Hobbit-sized side project for **Gandalf's Hot Pot Night** 🧙‍♂️🔥. It plans the
menu for second breakfast, keeps the pantry topped up, and sends an owl (well, a
Mailgun email) to the rest of the Fellowship when the broth is on.

## 🥘 What's in the pot?

| Broth | Heat | Best with |
|---|---|---|
| [Tookland Tomato](recipes/tookland-tomato-broth.md) | 🌿 Mild | sourdough, sharp cheddar, second helpings |
| [Bywater Bone Broth](recipes/bywater-bone-broth.md) | 🍖 Hearty | leeks, pork belly, an extra ladle |
| [Old Toby Miso](recipes/old-toby-miso.md) | 🌫️ Smoky | enoki, soft egg, longbottom leaf garnish |

## 🛒 Topping up the pantry

The shopping list lives in [`pantry/shopping-list.md`](pantry/shopping-list.md).
Run the restock script the morning of hot pot night and it pulls fresh produce
from the supplier API, drops the receipt in the pantry S3 bucket, and notifies
the Fellowship's Mailgun list:

```bash
pip install -r requirements.txt
python scripts/restock_pantry.py
```

## 🧺 Standing order with Farmer Maggot

Every Tuesday, GoCardless pulls a few silver pennies from Bilbo's account
and Farmer Maggot drops cabbages, leeks, and taters on the doorstep:

```bash
python scripts/farmer_maggot_standing_order.py
```

## 🕳️ The Deep Cellar (broth archive)

Sam keeps every batch of bone broth he's ever made in Azure cold storage.
On hot pot night we pull yesterday's batch back up so dinner doesn't depend
on a fresh boil:

```bash
python scripts/deep_cellar.py batches/2026-06-29-bywater-bone.jsonl
```

## 🤖 Taste-test the broth

We snap a photo of the pot and let an AI head chef score it:

```bash
python scripts/taste_test.py photos/2026-06-30.jpg "more leek, less heat, simmered 4h"
```

Third-party integrations (Slack, Stripe, SendGrid, Discord, Telegram, Intercom,
OpenAI, Hugging Face, Mapbox, Figma) all live in [`integrations.py`](integrations.py).

## 🔔 Telling the Fellowship

```bash
python scripts/owl_post.py --who fellowship --when "11 of the clock"
```

## 🧙 House rules
1. Second breakfast is **not optional**.
2. The broth waits for no one. Be precise.
3. Always make enough for unexpected dwarves (there are always unexpected dwarves).
4. Do **not** let Pippin near the salt.
