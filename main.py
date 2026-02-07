import firebase_admin
from firebase_admin import credentials, db

cred = credentials.Certificate("serviceAccountKey.json")

firebase_admin.initialize_app(cred, {
    "databaseURL": "https://sleepwell-ff2d3-default-rtdb.firebaseio.com/"
})

uid = "0ewgetog5qglqwLb6vKFRUJ94iV2"

ref = db.reference(f"users/{uid}")
user_data = ref.get()

print(user_data)
