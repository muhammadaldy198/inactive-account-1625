import os

# Rent money stays rent money; the chart can wait.

TEXT = "Past me, don't ape that memecoin with the $1,200 rent money: in nine minutes the dev dumps 40% of supply, your bag is worth $11, and the admin who shilled it becomes 'inactive account.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
