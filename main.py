# Entry program for a make.fun one-line contest.
LINE = "I bought a standing desk for my health. Now I get tired in a much more expensive position."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
