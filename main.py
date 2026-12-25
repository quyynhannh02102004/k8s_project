from pathlib import Path

input_dir = Path("./tpch")
output_dir = Path("./tpch_csv")

output_dir.mkdir(parents=True, exist_ok=True)

for file_path in input_dir.glob("*.tbl"):
    output_path = output_dir / f"{file_path.stem}.csv"

    with file_path.open("r", encoding="utf-8") as src, \
         output_path.open("w", encoding="utf-8", newline="") as dst:
        for line in src:
            line = line.rstrip("\r\n")

            # Remove trailing delimiter of original TPCH row
            if line.endswith("|"):
                line = line[:-1]

            # Remove the last column
            line = line.rsplit("|", 1)[0]

            # Write CSV using | as delimiter
            dst.write(line + "\n")

    print(f"Converted: {file_path.name} -> {output_path.name}")