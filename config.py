import os

GROQ_API_KEY = os.getenv(
    "GROQ_API_KEY"
)
REQUIRED_FIELDS = [
    "destination",
    "weight",
    "length",
    "width",
    "height",
    "cargo_type",
    "dangerous_goods"
]