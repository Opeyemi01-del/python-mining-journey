import argparse, csv, json

#goal 4: default price(USD pee tonne of metal) for each mineral
DEFAULT_PRICES = {"copper": 9500.0, "nickel": 16000.0, "zinc": 2800.0}


class Deposit:
    def __init__(self, name, mineral, tonnage, grade):
        self.name = name
        self.mineral = mineral
        self.tonnage = tonnage
        self.grade = grade

    def contained_metal(self):
        return self.tonnage * self.grade / 100

    def in_situ_value(self, price):
        return self.contained_metal() * price

    #goal 2: readable text for print(deposit)
    def __str__(self):
        return (f"{self.name} ({self.mineral}): "
                f"{self.tonnage:,.0f} t at {self.grade}% grade")


def load_deposits(path):
    deposits = []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            deposits.append(Deposit(
                row["name"],
                row["mineral"],
                float(row["tonnage"]),
                float(row["grade"]),
            ))
    return deposits

def parse_prices(items):
    """Turn ['copper=9500', 'zinc=3000'] into a dict, starting from the defaults."""
    prices = dict(DEFAULT_PRICES)
    for item in items or []:
        try:
            mineral, value = item.split("=", 1)
            mineral = mineral.strip().lower()
            value = float(value.strip())
            if not mineral or value < 0:
                raise ValueError
            prices[mineral] = value
        except (ValueError, AttributeError):
            raise SystemExit(
                f"Bad --price '{item}'. Use mineral=price, e.g. copper=9500"
            )
    return prices
    

def main():
    parser = argparse.ArgumentParser(description="In-situ deposit value report")
    parser.add_argument("--price", action="append", metavar="MINERAL=PRICE",
                        help="mineral=price in USD per tonne; repeat for several,"
                             "e.g. --price copper=9500 --price zinc=2800")
    parser.add_argument("--mineral", help="only report this mineral")
    parser.add_argument("--input", default="deposit.csv")
    parser.add_argument("--output", default="report.json")
    args = parser.parse_args()

    prices = parse_prices(args.price)

    # goal 3: friendly messages instead of a traceback
    try:
       deposits = load_deposits(args.input)
    except FileNotFoundError:
        raise SystemExit(f"Error: input file '{args.input}' was not found.")

    if args.mineral:
        deposits = [d for d in deposits
                    if d.mineral.lower() == args.mineral.lower()]
        if not deposits:
            raise SystemExit(f"No deposits found for mineral '{args.mineral}'.")


    rows = []
    missing = set()
    for d in deposits:
        price = prices.get(d.mineral.lower())
        if price is None:
            missing.add(d.mineral)
        rows.append({
            "name": d.name,
            "mineral": d.mineral,
            "contained_metal": round(d.contained_metal(), 1),
            "price_used": price,
            "in_situ_value": None if price is None
                             else round(d.in_situ_value(price), 2)
        })

    report = {
        "deposits": rows,
        "total_value": round(
            sum(r["in_situ_value"] for r in rows
                if r["in_situ_value"] is not None),
            2
        ),
    }

    if missing:
        report["minerals_without_price"] = sorted(missing)
        print(f"Warning: no price for {','.join(sorted(missing))}; "
              "excluded from total.")

    with open(args.output, "w") as f:
        json.dump(report, f, indent=2)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()







