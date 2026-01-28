import json
import os

PROFILE_FILE = "data/profiles.json"

def load_profiles():
    if not os.path.exists(PROFILE_FILE):
        return {}
    with open(PROFILE_FILE, "r") as f:
        return json.load(f)

def save_profiles(data):
    with open(PROFILE_FILE, "w") as f:
        json.dump(data, f, indent=4)

def get_student_profile(student_id):
    profiles = load_profiles()
    return profiles.get(student_id, {"weak": [], "strong": []})

def update_student_profile(student_id, weak, strong):
    profiles = load_profiles()
    profiles[student_id] = {"weak": weak, "strong": strong}
    save_profiles(profiles)
