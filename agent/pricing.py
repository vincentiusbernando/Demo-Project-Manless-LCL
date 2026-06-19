def calculate_price(session):

    import re

    def to_number(value):

        if value is None:
            return 0

        value = str(value).lower()

        match = re.search(
            r'(\d+(?:\.\d+)?)',
            value
        )

        if match:
            return float(match.group(1))

        return 0


    weight = to_number(
        session["weight"]
    )

    length = to_number(
        session["length"]
    )

    width = to_number(
        session["width"]
    )

    height = to_number(
        session["height"]
    )

    volume = length * width * height

    volume_weight = volume * 250

    chargeable = max(
        weight,
        volume_weight
    )

    price = chargeable * 2500

    return {
        "volume": volume,
        "chargeable_weight": chargeable,
        "price": int(price)
    }