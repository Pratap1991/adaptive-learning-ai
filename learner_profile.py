import json
import os

# Directory and file paths
DATA_DIR = "data"
PROFILE_FILE = os.path.join(DATA_DIR, "profiles.json")

def ensure_data_file():
    """Ensure data directory and profile file exist."""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    if not os.path.exists(PROFILE_FILE):
        with open(PROFILE_FILE, "w") as f:
            json.dump({}, f)

def load_profiles():
    ensure_data_file()
    with open(PROFILE_FILE, "r") as f:
        return json.load(f)

def save_profiles(data):
    ensure_data_file()
    with open(PROFILE_FILE, "w") as f:
        json.dump(data, f, indent=4)

def get_student_profile(student_id):
    profiles = load_profiles()
    return profiles.get(student_id, {"weak": [], "strong": []})

def update_student_profile(student_id, weak, strong):
    profiles = load_profiles()
    profiles[student_id] = {
        "weak": list(set(weak)),
        "strong": list(set(strong))
    }
    save_profiles(profiles)
