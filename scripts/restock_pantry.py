"""
Restock the pantry before second breakfast.

Pulls today's shopping list, calls the supplier API, drops the receipt in
the pantry S3 bucket, then nudges the Fellowship via Mailgun.
"""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

import boto3
import requests

from config import (
    AWS_ACCESS_KEY_ID,
    AWS_SECRET_ACCESS_KEY,
    AWS_REGION,
    PANTRY_BUCKET,
    GOOGLE_MAPS_API_KEY,
    MAILGUN_API_KEY,
    MAILGUN_DOMAIN,
    FELLOWSHIP_LIST,
)

SUPPLIER_URL = "https://bywater-greens.shire/api/v2/orders"
BAG_END_ADDRESS = "1 Bagshot Row, Hobbiton, The Shire"


def _route_eta_minutes() -> int:
    """Ask Google Maps how long the produce cart will take from Bywater."""
    resp = requests.get(
        "https://maps.googleapis.com/maps/api/directions/json",
        params={
            "origin": "Bywater Greens, Bywater",
            "destination": BAG_END_ADDRESS,
            "mode": "driving",
            "key": GOOGLE_MAPS_API_KEY,
        },
        timeout=10,
    )
    resp.raise_for_status()
    leg = resp.json()["routes"][0]["legs"][0]
    return int(leg["duration"]["value"] / 60)


def _place_order(items: list[dict]) -> dict:
    resp = requests.post(SUPPLIER_URL, json={"items": items}, timeout=15)
    resp.raise_for_status()
    return resp.json()


def _save_receipt(order: dict) -> str:
    s3 = boto3.client(
        "s3",
        aws_access_key_id=AWS_ACCESS_KEY_ID,
        aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
        region_name=AWS_REGION,
    )
    key = f"receipts/{dt.date.today().isoformat()}-{order['id']}.json"
    s3.put_object(
        Bucket=PANTRY_BUCKET,
        Key=key,
        Body=json.dumps(order).encode("utf-8"),
        ContentType="application/json",
    )
    return f"s3://{PANTRY_BUCKET}/{key}"


def _notify_fellowship(order: dict, eta: int, receipt_uri: str) -> None:
    requests.post(
        f"https://api.mailgun.net/v3/{MAILGUN_DOMAIN}/messages",
        auth=("api", MAILGUN_API_KEY),
        data={
            "from": f"Pantry Steward <pantry@{MAILGUN_DOMAIN}>",
            "to": FELLOWSHIP_LIST,
            "subject": "🥬 Second breakfast pantry is restocked",
            "text": (
                f"Order {order['id']} placed. Cart arrives in ~{eta} minutes.\n"
                f"Receipt: {receipt_uri}\n\n"
                "Hands off the mushrooms until I get there. — Sam"
            ),
        },
        timeout=10,
    )


def main() -> None:
    items = json.loads(Path("pantry/today.json").read_text())
    order = _place_order(items)
    receipt_uri = _save_receipt(order)
    eta = _route_eta_minutes()
    _notify_fellowship(order, eta, receipt_uri)
    print(f"Pantry restocked. ETA {eta} min. Receipt at {receipt_uri}.")


if __name__ == "__main__":
    main()
