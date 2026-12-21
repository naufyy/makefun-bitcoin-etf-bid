import os

ENTRY = "Bitcoin outperforms AI stocks in 12 months: BlackRock's ETF buys every weekday, while AI multiples must survive every single earnings call."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
