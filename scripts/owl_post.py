"""Send an owl (Mailgun email) to the Fellowship when the broth is on."""

import click
import requests

from config import MAILGUN_API_KEY, MAILGUN_DOMAIN, FELLOWSHIP_LIST


@click.command()
@click.option("--who", default="fellowship", help="Distribution list name.")
@click.option("--when", required=True, help="Human-friendly time, e.g. '11 of the clock'.")
def send(who: str, when: str) -> None:
    to = FELLOWSHIP_LIST if who == "fellowship" else f"{who}@{MAILGUN_DOMAIN}"
    resp = requests.post(
        f"https://api.mailgun.net/v3/{MAILGUN_DOMAIN}/messages",
        auth=("api", MAILGUN_API_KEY),
        data={
            "from": f"Bag End Kitchen <kitchen@{MAILGUN_DOMAIN}>",
            "to": to,
            "subject": "🍲 Second breakfast: the broth is on",
            "text": f"Be at Bag End by {when}. There will be taters. — Frodo",
        },
        timeout=10,
    )
    resp.raise_for_status()
    click.echo(f"Owl sent to {to} (status {resp.status_code}).")


if __name__ == "__main__":
    send()
