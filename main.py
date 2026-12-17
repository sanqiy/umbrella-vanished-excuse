LINE = (
    "I did not vanish, I resigned: you only call when it rains, leave me "
    "dripping in hallways, and once lent me to your cousin. I live in a "
    "taxi now, where the driver at least checks the back seat."
)


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
