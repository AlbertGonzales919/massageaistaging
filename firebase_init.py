import firebase_admin
from firebase_admin import credentials, db

def init_firebase():
    
    if not firebase_admin._apps:
        cred = credentials.Certificate("serviceAccountKey.json")
        firebase_admin.initialize_app(cred, {
            "databaseURL": "https://sleepwell-ff2d3-default-rtdb.firebaseio.com/"
        })
        print("Firebase initialized successfully")
    else:
        print("Firebase already initialized")
