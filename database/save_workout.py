import json
from datetime import datetime

def save_workout(exercise, reps):

    data = {
        "exercise": exercise,
        "reps": reps,
        "calories": reps * 0.5,
        "date": str(datetime.now())
    }

    try:
        with open("workout_history.json", "r") as file:
            workouts = json.load(file)

    except:
        workouts = []

    workouts.append(data)

    with open("workout_history.json", "w") as file:
        json.dump(workouts, file, indent=4)

    print("Workout Saved")