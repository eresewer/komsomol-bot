import json

def load_verif_list():
    try:
        with open("data/verif.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def is_verified(user_id: int) -> bool:
    verif_list = load_verif_list()
    return user_id in verif_list
