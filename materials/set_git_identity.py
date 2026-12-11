"""Set this repository's future Git author identity without rewriting history."""
import subprocess
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parents[1]

def main():
    subprocess.run(["git", "config", "--local", "user.name", "danik"], cwd=REPO_DIR, check=True)
    subprocess.run(["git", "config", "--local", "user.email", "filippi.danila08@gmail.com"], cwd=REPO_DIR, check=True)
    print("Configured Git author for future commits; existing history was not changed.")

if __name__ == "__main__":
    main()
