import csv
import os

LOG_FILE = "data/logs.csv"

def log_interaction(student_id, topic, score):
    file_exists = os.path.isfile(LOG_FILE)
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["student_id", "topic", "score"])
        writer.writerow([student_id, topic, score])
