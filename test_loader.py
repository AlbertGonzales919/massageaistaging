# test_loader.py
from firebase_init import init_firebase
from data_loader import get_user_data

init_firebase()

uid = "Hq0J6t0WFObWAhEeylNgjDmIPOJ2"  
data = get_user_data(uid)

print("Fetched data:")
print(data)
