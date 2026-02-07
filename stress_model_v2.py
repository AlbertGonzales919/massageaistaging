from datetime import datetime

def count_quizzes(quizzes_node: dict) -> int:
  
    count = 0
    for session in quizzes_node.values():
        if isinstance(session, dict):
            count += len(session)
    return count


def parse_schedule(schedule_node: dict):
    """
    schedule
      └─ schedule_id
          ├─ day
          └─ time
    """
    if not schedule_node:
        return 0, 0

    # Take the first schedule entry
    sched = next(iter(schedule_node.values()))

    # Days
    days = sched.get("day", "")
    class_days = len(days) if isinstance(days, str) else 0

    # Time
    long_class_penalty = 0
    time_str = sched.get("time", "")

    try:
        start, end = time_str.replace("–", "-").split("-")
        start_dt = datetime.strptime(start, "%H:%M")
        end_dt = datetime.strptime(end, "%H:%M")
        duration = (end_dt - start_dt).seconds / 3600
        if duration >= 3:
            long_class_penalty = 1
    except Exception:
        pass

    return class_days, long_class_penalty


def infer_stress_from_user(user_data: dict) -> float:
    quizzes = user_data.get("quizzes", {})
    schedule = user_data.get("schedule", {})

    quiz_count = count_quizzes(quizzes)
    class_days, long_class_penalty = parse_schedule(schedule)

    stress = (
        quiz_count * 1.5 +
        class_days * 1.2 +
        long_class_penalty
    )

    return max(0, min(10, round(stress, 2)))
