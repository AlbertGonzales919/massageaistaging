from firebase_init import init_firebase
from data_loader import get_user_data
from stress_model_v2 import infer_stress_from_user


init_firebase()

uid = "hZ75O8sFCtRYu3lEWdiVTY3lIxJ3"

user_data = get_user_data(uid)

if not user_data:
    print("No data found")
    exit()

stress = infer_stress_from_user(user_data)

print("UID:", uid)
print("Stress score:", stress)
