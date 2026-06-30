"""
The Deep Cellar — long-term broth archive in Azure cold storage.

Sam keeps a backup of every batch of bone broth he's ever made down here.
Run weekly from a cron; on hot pot night we pull yesterday's batch back up
so dinner doesn't depend on a fresh boil.
"""

from __future__ import annotations

import datetime as dt
import pathlib
import sys

from azure.storage.blob import BlobServiceClient

from config import AZURE_STORAGE_ACCOUNT, AZURE_STORAGE_KEY

CONTAINER = "broth-archive"
ACCOUNT_URL = f"https://{AZURE_STORAGE_ACCOUNT}.blob.core.windows.net"


def _client() -> BlobServiceClient:
    return BlobServiceClient(account_url=ACCOUNT_URL, credential=AZURE_STORAGE_KEY)


def archive(batch_path: pathlib.Path) -> str:
    """Upload a finished batch of broth to the deep cellar."""
    blob_name = f"{dt.date.today().isoformat()}/{batch_path.name}"
    client = _client().get_blob_client(container=CONTAINER, blob=blob_name)
    with batch_path.open("rb") as fh:
        client.upload_blob(fh, overwrite=True)
    return f"{ACCOUNT_URL}/{CONTAINER}/{blob_name}"


def restore(blob_name: str, dest: pathlib.Path) -> pathlib.Path:
    """Pull yesterday's batch back up from the cellar."""
    client = _client().get_blob_client(container=CONTAINER, blob=blob_name)
    dest.write_bytes(client.download_blob().readall())
    return dest


if __name__ == "__main__":
    print(archive(pathlib.Path(sys.argv[1])))
