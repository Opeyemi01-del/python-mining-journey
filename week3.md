# Week 3: Files, classes and the command line

I'll teach each concept with a parallel example (shipments instead of deposits), so you can write the actual Deposit exercise yourself.

## 1. Reading and writing files

```python
with open("notes.txt", "w") as f:    # "w" = write (overwrites), "a" = append, "r" = read (default)
    f.write("hello\n")

with open("notes.txt") as f:
    text = f.read()                  # whole file as one string
```

`with` closes the file automatically, even if an error occurs. There's no direct JS equivalent; the closest is a `try/finally` that always calls `close()`.

## 2. CSV and JSON

```python
import csv, json

with open("shipments.csv", newline="") as f:
    for row in csv.DictReader(f):    # each row is a dict keyed by the header line
        print(row["name"], row["tonnes"])

with open("report.json", "w") as f:
    json.dump(data, f, indent=2)     # write to a file

data = json.load(f)                  # read from a file object
s = json.dumps(data)                 # to a string
data = json.loads(s)                 # from a string
```

**Gotcha:** `csv` gives you everything as strings. `row["tonnes"]` is `"1500"`, so convert with `float(...)` or `int(...)`.

**JS comparison:** `json.loads(string)` ≈ `JSON.parse(string)`, and `json.dumps(obj)` ≈ `JSON.stringify(obj)`. The versions without the `s` work on files instead of strings.

## 3. Classes

```python
class Shipment:
    def __init__(self, name, commodity, tonnes, moisture_pct):
        self.name = name
        self.commodity = commodity
        self.tonnes = tonnes
        self.moisture_pct = moisture_pct

    def dry_tonnes(self):
        return self.tonnes * (1 - self.moisture_pct / 100)

s = Shipment("Lot A", "copper conc", 1000, 8)
print(s.dry_tonnes())   # 920.0
```

| JavaScript | Python |
|---|---|
| `constructor(...)` | `def __init__(self, ...)` |
| `this.x` | `self.x` |
| methods implicitly get `this` | `self` must be the **first parameter** of every method |
| `new Shipment(...)` | `Shipment(...)` (no `new`) |

The most common beginner error is forgetting `self` in the method signature, which gives a confusing "takes 0 positional arguments but 1 was given" error.

## 4. argparse (command-line tools)

```python
import argparse

parser = argparse.ArgumentParser(description="Shipment report")
parser.add_argument("price", type=float, help="price per dry tonne")
parser.add_argument("--input", default="shipments.csv")
args = parser.parse_args()

print(args.price, args.input)
```

Run it with `python report.py 850 --input other.csv`. You get `--help` for free, and `type=float` does the conversion for you. This replaces JS's `process.argv`, which makes you parse everything manually.

## 5. Putting it together

```python
import argparse, csv, json

class Shipment:
    def __init__(self, name, commodity, tonnes, moisture_pct):
        self.name = name
        self.commodity = commodity
        self.tonnes = tonnes
        self.moisture_pct = moisture_pct

    def dry_tonnes(self):
        return self.tonnes * (1 - self.moisture_pct / 100)

    def revenue(self, price):
        return self.dry_tonnes() * price


def load_shipments(path):
    shipments = []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            shipments.append(Shipment(
                row["name"], row["commodity"],
                float(row["tonnes"]), float(row["moisture_pct"]),
            ))
    return shipments


def main():
    parser = argparse.ArgumentParser(description="Shipment revenue report")
    parser.add_argument("price", type=float, help="price per dry tonne")
    parser.add_argument("--input", default="shipments.csv")
    parser.add_argument("--output", default="report.json")
    args = parser.parse_args()

    shipments = load_shipments(args.input)
    report = {
        "price": args.price,
        "shipments": [
            {"name": s.name, "dry_tonnes": round(s.dry_tonnes(), 1),
             "revenue": round(s.revenue(args.price), 2)}
            for s in shipments
        ],
    }
    report["total_revenue"] = round(sum(x["revenue"] for x in report["shipments"]), 2)

    with open(args.output, "w") as f:
        json.dump(report, f, indent=2)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
```

`if __name__ == "__main__":` means "only run `main()` when this file is executed directly, not when it's imported." It's a standard Python idiom you'll see everywhere.

---

# Your comprehension task

Build the Deposit exercise from scratch, without copying the example above.

**1. Create `deposits.csv`** with 5 rows:

```
name,mineral,tonnage,grade
North Pit,copper,2500000,0.85
Ridge,copper,1200000,1.2
Creek Zone,nickel,800000,1.9
Deep Lode,zinc,3000000,4.5
East Flank,copper,500000,0.6
```

**2. Write `deposits.py`** containing:
- A `Deposit` class with `__init__(self, name, mineral, tonnage, grade)`
- A method `contained_metal()` returning tonnage × grade / 100 (grade is in %, so the result is tonnes of metal)
- A method `in_situ_value(price)` returning contained metal × price (price is USD per tonne of metal)
- A `load_deposits(path)` function using `csv.DictReader` with `with open(...)`
- `argparse` with a required `price` argument
- A JSON summary report with each deposit's contained metal and value, plus a total

**3. Run it:** `python deposits.py 9500`

**Self-check:**
- Copper at 9500 should give North Pit about 21,250 t contained metal and about $201.9M value.
- You used `self` in every method, `float()` on the CSV values, and `with open` for both files.
- `python deposits.py --help` shows your description.

**Stretch goals (these really test understanding):**
1. Add an optional `--mineral copper` flag that filters deposits before reporting.
2. Add a `__str__` method so `print(deposit)` gives a readable line.
3. Handle a missing file gracefully with `try/except FileNotFoundError`.
4. Think about why a single price makes little sense for a mixed-mineral CSV like the one above, and how you'd fix it (a dict of prices by mineral, perhaps).

Paste your code when you're done and I'll review it, or send me any error messages if you get stuck. I can also explain anything above in more depth, such as `self` or how `with` works.