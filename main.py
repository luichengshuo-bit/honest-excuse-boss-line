"""The Honest Excuse: an uncomfortably honest boss excuse for a missed deadline."""
import os

SENTENCE = "I overslept because my calendar offered a 9 AM synergy sync and my soul simply refused to load."

def main():
    target_dir = "/output"
    file_name = "entry.txt"
    try:
        os.makedirs(target_dir, exist_ok=True)
        file_path = os.path.join(target_dir, file_name)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except (PermissionError, OSError):
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(SENTENCE)

if __name__ == "__main__":
    main()
