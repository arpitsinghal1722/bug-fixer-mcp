import os
import subprocess

LOG_FILE = "logs/error.log"

FIXES = {
    "division by zero":
"""try:
    a = 10 / 2
    print(a)
except Exception as e:
    print(e)
""",

    "list index out of range":
"""arr=[1,2,3]

if len(arr) > 2:
    print(arr[2])
"""
}


def read_errors():

    if not os.path.exists(LOG_FILE):

        return []

    with open(LOG_FILE, "r") as f:

        return f.read().splitlines()


def apply_fix():

    errors = read_errors()

    if not errors:

        print("No errors")

        return


    subprocess.run(
        ["git", "checkout", "-b", "fix/auto"],
        capture_output=True
    )


    fixed = []

    for err in errors:

        if err in FIXES:

            fixed.append(FIXES[err])


    with open("fixed_app.py", "w") as f:

        f.write("\n".join(fixed))


    subprocess.run(["git", "add", "."])

    subprocess.run(
        ["git", "commit", "-m", "AI auto fixed errors"],
        capture_output=True
    )

    print("Fix committed")


if __name__ == "__main__":

    apply_fix()