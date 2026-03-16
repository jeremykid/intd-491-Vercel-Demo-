from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from torchvision import datasets


def build_stats(train_dataset: datasets.MNIST, test_dataset: datasets.MNIST) -> dict[str, object]:
    train_counts = Counter(int(label) for label in train_dataset.targets.tolist())
    test_counts = Counter(int(label) for label in test_dataset.targets.tolist())

    return {
        "dataset_name": "MNIST",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "labels": list(range(10)),
        "summary": {
            "classes": 10,
            "image_size": [28, 28],
            "flattened_features": 784,
            "pixel_value_range": [0, 255],
            "train_samples": len(train_dataset),
            "test_samples": len(test_dataset),
        },
        "class_counts": {
            "train": [train_counts[digit] for digit in range(10)],
            "test": [test_counts[digit] for digit in range(10)],
        },
        "preview_file": "/data/mnist_preview.csv",
    }


def write_preview_csv(dataset: datasets.MNIST, output_path: Path, sample_count: int) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["label", *[f"pixel_{index:03d}" for index in range(784)]]

    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()

        for index in range(sample_count):
            image, label = dataset[index]
            flattened = np.asarray(image, dtype=np.uint8).reshape(-1)
            row = {"label": int(label)}
            row.update({f"pixel_{pixel_index:03d}": int(value) for pixel_index, value in enumerate(flattened)})
            writer.writerow(row)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate static MNIST metadata for the frontend.")
    parser.add_argument(
        "--data-dir",
        default=".cache/mnist",
        help="Directory used by torchvision to cache the raw MNIST files.",
    )
    parser.add_argument(
        "--output-dir",
        default="public/data",
        help="Directory where frontend-readable files will be written.",
    )
    parser.add_argument(
        "--preview-samples",
        type=int,
        default=5,
        help="Number of flattened preview samples to write to CSV.",
    )
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    train_dataset = datasets.MNIST(root=data_dir, train=True, download=True)
    test_dataset = datasets.MNIST(root=data_dir, train=False, download=True)

    stats = build_stats(train_dataset, test_dataset)

    with (output_dir / "mnist_stats.json").open("w", encoding="utf-8") as handle:
        json.dump(stats, handle, indent=2)
        handle.write("\n")

    write_preview_csv(train_dataset, output_dir / "mnist_preview.csv", args.preview_samples)
    print(f"Wrote {output_dir / 'mnist_stats.json'}")
    print(f"Wrote {output_dir / 'mnist_preview.csv'}")


if __name__ == "__main__":
    main()

