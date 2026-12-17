"""The One Reply That Ends Any Group-Chat Argument: a mock-official ruling."""

LINE = (
    "Official ruling: both sides are right, nobody is getting the last "
    "word, and the next reply volunteers to host Christmas."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
