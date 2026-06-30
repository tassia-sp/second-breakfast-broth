# Deploy keys for the Cookhouse

The cookhouse server (`cookhouse.bagend.shire`) lives behind the kitchen
garden. Two private keys live here so the Morning Cook workflow can SSH in
to start the stove and pre-warm the broth pots.

- `cookhouse_id_rsa` — legacy RSA key, still trusted by the old wood-fired stove.
- `cookhouse_id_ed25519_openssh` — newer OpenSSH key for the induction hob.

> TODO(sam): rotate these after Weathertop. I keep meaning to. — S.G.
