import os


# Holding a plumber's flashlight makes the delay concrete and easy to picture.
# The speaker mistakes an awkward favor for a job, keeping the joke human.
# Ending on "resign" delivers the turn without explaining it afterward.
EXCUSE = "Sorry I'm late. The plumber handed me a flashlight and I didn't know how to resign."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry:
        entry.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
