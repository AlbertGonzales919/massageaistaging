from firebase_admin import db

def get_user_data(uid):
    ref = db.reference(f"users/{uid}")
    user_data = ref.get()
    if not user_data:
        print(f"No data found for UID: {uid}")
        return {}
    return user_data


def load_all_data():
    """
    Loads ALL users data from Firebase.
    """
    ref = db.reference("users")
    data = ref.get()

    if not data:
        print("No users data found.")
        return {}

    return data
