from config import REQUIRED_FIELDS

def create_session():

    return {
        "destination": None,
        "weight": None,
        "length": None,
        "width": None,
        "height": None,
        "cargo_type": None,
        "dangerous_goods": None
    }


def get_missing_fields(session):

    missing = []

    for field in REQUIRED_FIELDS:

        if session.get(field) is None:
            missing.append(field)

    return missing