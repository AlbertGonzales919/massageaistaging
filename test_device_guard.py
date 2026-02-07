from firebase_init import init_firebase
from device_guard import is_device_allowed

init_firebase()

uid = "allowed_devices"
device_id = "PI2221"  # try pi_02 also

print("Allowed?", is_device_allowed(uid, device_id))
