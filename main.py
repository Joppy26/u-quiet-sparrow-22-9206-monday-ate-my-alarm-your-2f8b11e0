import os

LINE = "Monday didn't just eat my alarm, it left a note on the fridge saying 'see you at noon, champ'."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
