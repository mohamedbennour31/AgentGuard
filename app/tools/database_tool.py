DATABASE = {
    "user_1": {
        "name": "Alice",
        "role": "analyst"
    },
    "user_2": {
        "name": "Bob",
        "role": "admin"
    }
}


def get_user(user_id: str) -> dict:
    return DATABASE.get(
        user_id,
        {"error": "User not found"}
    )
