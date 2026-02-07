from firebase_init import init_firebase
from device_guard import is_device_allowed
from data_loader import get_user_data
from stress_model_v2 import infer_stress_from_user  # adjust if your file name differs

print("[1] starting...")

init_firebase()
print("[2] firebase initialized")

uid = "23232edpyad232"
device_id = "PI01"

print(f"[3] uid={uid}")
print(f"[4] device_id={device_id}")

# 1) Device check
allowed = is_device_allowed(uid, device_id)
print(f"[5] is_device_allowed -> {allowed}")

if not allowed:
    print("❌ BLOCKED: device not allowed")
    raise SystemExit(1)

print("[6] device allowed ✅")

# 2) Fetch user data
user_data = get_user_data(uid)
print("[7] user data fetched")
print("[8] keys:", list(user_data.keys()) if isinstance(user_data, dict) else type(user_data))

if not user_data:
    print("❌ No user data found")
    raise SystemExit(1)

# 3) Compute stress
stress = infer_stress_from_user(user_data)
print("[9] stress computed ✅", stress)
