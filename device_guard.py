from firebase_admin import db

def is_device_allowed(uid: str, device_id: str) -> bool:
    if not device_id:
        return False

    ref = db.reference(f"users/allowed_devices/{device_id}")
    return ref.get() is True
