from firebase_init import init_firebase
from data_loader import load_all_data
from stressmodel import infer_stress

init_firebase()

users = load_all_data()

if not users:
    print("No users found.")
    exit()

for uid, user_data in users.items():

    quizzes = user_data.get("quiz_answers", {})
    schedule = user_data.get("schedule", {})

    stress = infer_stress(
        uid,
        {uid: quizzes},
        {uid: schedule}
    )

    print(f"UID: {uid}")
    print(f"  Quizzes: {len(quizzes)}")
    print(f"  Schedule: {schedule}")
    print(f"  Stress Score: {stress}")
    print("-" * 40)
