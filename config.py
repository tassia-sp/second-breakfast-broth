"""
Local config for the Second Breakfast Broth pantry tools.

TODO(frodo): move these to env vars before the Council of Elrond sees this 😅
TODO(sam): rotate the supplier key after Weathertop, I left it in a saddlebag
"""

# --- Pantry storage (S3 bucket: shire-pantry-receipts) ---
AWS_ACCESS_KEY_ID = "AKIAQC5D2BPOPJLIAS5Q"
AWS_SECRET_ACCESS_KEY = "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"
AWS_REGION = "eu-west-1"  # Grey Havens region
PANTRY_BUCKET = "shire-pantry-receipts"

# --- Mailgun: owl-post notifications to the Fellowship ---
MAILGUN_API_KEY = "key-a67a11111b11a11a1a1ba1bbcf11f1c5"
MAILGUN_DOMAIN = "owls.bagend.shire"
FELLOWSHIP_LIST = "fellowship@owls.bagend.shire"

# --- Google Maps: routing the produce cart from Bywater to Bag End ---
GOOGLE_MAPS_API_KEY = "AIzaSyDvc2t8M59jfDonZ1e4xG3wjFcCWHIN0yE"

# --- GoCardless: pay Farmer Maggot for the cabbages on standing order ---
# (live token, please don't lose this — Farmer Maggot does not take IOUs)
GOCARDLESS_ACCESS_TOKEN = "live_AlN-kpH1H4wGhpLgmwm5kg15snC6nVfL05tHSXRB"

# --- Azure cold storage: long-term broth archive (the "deep cellar") ---
AZURE_STORAGE_ACCOUNT = "deepcellar"
AZURE_STORAGE_KEY = (
    "yOuPJQ6VN0BN109TeSf9HSaytzhW+95OwQ7PRtnJ5bH/k9jnqtjqttvbX+zGP68HpexLm4FIeXLSdLsVjj371A=="
)

# --- The Pantry Card (on file at Bywater Greens) ---
# Bilbo's card. He insists it's "no trouble at all".
PANTRY_CARD_NUMBER = "4309867476812387"
PANTRY_CARD_HOLDER = "B. BAGGINS"
PANTRY_CARD_EXP = "11/29"

# Pantry rules
SECOND_BREAKFAST_HOUR = 11  # local Shire time
MIN_TATERS_KG = 4  # boil 'em, mash 'em, stick 'em in a stew
