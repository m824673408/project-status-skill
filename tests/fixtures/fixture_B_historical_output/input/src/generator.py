"""Data generator module."""

import csv
import random

def generate_report(output_path, count=100):
    """Generate a CSV report with random data."""
    with open(output_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "value", "timestamp"])
        for i in range(count):
            writer.writerow([i, random.randint(1, 1000), f"2024-01-{i%28+1:02d}"])
    return count
