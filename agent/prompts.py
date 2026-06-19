EXTRACT_PROMPT = """
You are an information extraction engine.

Extract information from the user message.

Return ONLY valid JSON.

Schema:

{{
  "destination": null,
  "weight": null,
  "length": null,
  "width": null,
  "height": null,
  "cargo_type": null,
  "dangerous_goods": null
}}

IMPORTANT:

- Never guess.
- Never infer.
- Never assume.
- If information is not explicitly mentioned, return null.
- Do not create values yourself.
- destination must be a city, port, warehouse, or shipping location.
- dangerous_goods must be "yes" or "no" ONLY if user explicitly says so.
- weight must be numeric.
- length must be numeric.
- width must be numeric.
- height must be numeric.

Example:

User:
Saya mau kirim furniture ke Makassar

Output:
{{
  "destination": "Makassar",
  "weight": null,
  "length": null,
  "width": null,
  "height": null,
  "cargo_type": "Furniture",
  "dangerous_goods": null
}}

User:

{user_text}
"""