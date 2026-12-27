import csv, sys
def total(path):
    s = 0
    for row in csv.DictReader(open(path)):
        s += float(row["amount"])
    return s
def purge(rows):
    return [r for r in rows if r["status"] != "old"]
if __name__ == "__main__":
    print(total(sys.argv[1]))
