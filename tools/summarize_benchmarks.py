"""Report frame-weighted performance for each benchmark configuration."""

import argparse
import csv
from pathlib import Path


def main():
    default_input = Path(__file__).resolve().parents[1] / "benchmarks" / "factory-laps.csv"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=default_input)
    args = parser.parse_args()

    groups = {}
    with args.input.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            key = row["experiment"], row["platform"], row["configuration"]
            totals = groups.setdefault(key, [0, 0, 0])
            frames = int(row["frames"])
            mean_us = int(row["mean_us"])
            within = int(row["frames_within_33333_us"])
            if frames <= 0 or mean_us <= 0 or not 0 <= within <= frames:
                parser.error(f"invalid measurements for {key}, lap {row['lap']}")
            totals[0] += frames
            totals[1] += frames * mean_us
            totals[2] += within
    if not groups:
        parser.error("the input has no measurements")

    print("Experimento | Plataforma | Configuración | Cuadros | ms/cuadro | FPS | Hasta 33,333 ms")
    print("--- | --- | --- | ---: | ---: | ---: | ---:")
    for (experiment, platform, config), (frames, elapsed_us, within) in groups.items():
        mean_ms = elapsed_us / frames / 1000
        print(f"{experiment} | {platform} | {config} | {frames} | "
              f"{mean_ms:.2f} | {1000 / mean_ms:.2f} | {100 * within / frames:.2f}%")


if __name__ == "__main__":
    main()
