import pathlib

LINE = "You washed my blanket again — it took me three weeks to get it smelling right and you call that dirty."

def main():
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
