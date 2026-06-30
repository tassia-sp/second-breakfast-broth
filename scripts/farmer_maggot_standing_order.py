"""
Standing order with Farmer Maggot.

Every Tuesday, GoCardless pulls a few silver pennies from Bilbo's account
and drops 8 kg of cabbages, leeks, and second-breakfast taters on the
doorstep of Bag End. Do not let Frodo run this script — he gives Maggot
a fright every time.
"""

from __future__ import annotations

import gocardless_pro

from config import GOCARDLESS_ACCESS_TOKEN

MAGGOT_CUSTOMER_ID = "CU000HOBBIT0FARMR"
WEEKLY_AMOUNT_PENCE = 4200  # 42 silver pennies; Maggot does not haggle


def _client() -> gocardless_pro.Client:
    return gocardless_pro.Client(
        access_token=GOCARDLESS_ACCESS_TOKEN,
        environment="live",
    )


def place_weekly_order() -> str:
    """Charge Bilbo for this week's vegetables and return the payment id."""
    payment = _client().payments.create(
        params={
            "amount": WEEKLY_AMOUNT_PENCE,
            "currency": "GBP",
            "links": {"mandate": MAGGOT_CUSTOMER_ID},
            "description": "Weekly veg from Bywater Greens — cabbages, leeks, taters",
        }
    )
    return payment.id


if __name__ == "__main__":
    print(place_weekly_order())
