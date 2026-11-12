import sys
from pathlib import Path

import pandas as pd
from rich.console import Console
from rich.table import Table


def main():
    if len(sys.argv) != 2:
        print("Usage: python tools/table_tool.py data/servers.csv")
        return

    csv_file = Path(sys.argv[1])
    df = pd.read_csv(csv_file)

    # My filter: keep servers with 32 GB or more memory
    filtered = df[df["Memory_GB"] >= 32]

    console = Console()

    table = Table(title="Servers with 32 GB or More Memory")

    for column in filtered.columns:
        table.add_column(str(column))

    for _, row in filtered.iterrows():
        table.add_row(*[str(value) for value in row])

    console.print(table)

    output_file = Path("filtered_servers.csv")
    filtered.to_csv(output_file, index=False)

    print(f"Saved {output_file}")


if __name__ == "__main__":
    main()