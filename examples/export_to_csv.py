#!/usr/bin/env python3
"""
Export Aha.io data to CSV files.

This script demonstrates how to:
- Export features to CSV
- Export ideas to CSV
- Handle pagination for large datasets

Prerequisites:
    pip install ahapy

Usage:
    Set environment variables:
        export AHA_SUBDOMAIN="your-subdomain"
        export AHA_API_KEY="your-api-key"

    Then run:
        python export_to_csv.py
"""

import csv
import os
import sys
from datetime import datetime

try:
    from ahapy import AhaV1
except ImportError:
    print("Error: ahapy library not installed.")
    print("Install it with: pip install ahapy")
    sys.exit(1)


def get_credentials():
    """Get API credentials from environment variables."""
    subdomain = os.environ.get("AHA_SUBDOMAIN")
    api_key = os.environ.get("AHA_API_KEY")

    if not subdomain or not api_key:
        print("Error: Missing environment variables.")
        print("Please set AHA_SUBDOMAIN and AHA_API_KEY")
        sys.exit(1)

    return subdomain, api_key


def export_features_to_csv(aha, output_file="features_export.csv"):
    """Export all features to a CSV file."""
    print(f"\nExporting features to {output_file}...")

    features = aha.query("features")

    if not features:
        print("No features found to export.")
        return

    # Define CSV columns
    fieldnames = [
        "reference_num",
        "name",
        "workflow_status",
        "product",
        "release",
        "created_at",
        "updated_at",
        "url",
    ]

    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()

        for feature in features:
            writer.writerow(
                {
                    "reference_num": feature.get("reference_num", ""),
                    "name": feature.get("name", ""),
                    "workflow_status": feature.get("workflow_status", {}).get(
                        "name", ""
                    ),
                    "product": feature.get("product", {}).get("name", ""),
                    "release": feature.get("release", {}).get("name", ""),
                    "created_at": feature.get("created_at", ""),
                    "updated_at": feature.get("updated_at", ""),
                    "url": feature.get("url", ""),
                }
            )

    print(f"Exported {len(features)} features to {output_file}")


def export_ideas_to_csv(aha, output_file="ideas_export.csv"):
    """Export all ideas to a CSV file."""
    print(f"\nExporting ideas to {output_file}...")

    ideas = aha.query("ideas")

    if not ideas:
        print("No ideas found to export.")
        return

    # Define CSV columns
    fieldnames = [
        "reference_num",
        "name",
        "workflow_status",
        "visibility",
        "num_endorsements",
        "created_at",
        "url",
    ]

    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()

        for idea in ideas:
            writer.writerow(
                {
                    "reference_num": idea.get("reference_num", ""),
                    "name": idea.get("name", ""),
                    "workflow_status": idea.get("workflow_status", {}).get("name", ""),
                    "visibility": idea.get("visibility", ""),
                    "num_endorsements": idea.get("num_endorsements", 0),
                    "created_at": idea.get("created_at", ""),
                    "url": idea.get("url", ""),
                }
            )

    print(f"Exported {len(ideas)} ideas to {output_file}")


def export_releases_to_csv(aha, product_id, output_file="releases_export.csv"):
    """Export releases for a product to a CSV file."""
    print(f"\nExporting releases for product {product_id} to {output_file}...")

    releases = aha.query(f"products/{product_id}/releases")

    if not releases:
        print(f"No releases found for product {product_id}.")
        return

    # Define CSV columns
    fieldnames = [
        "reference_num",
        "name",
        "release_date",
        "released",
        "created_at",
        "url",
    ]

    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()

        for release in releases:
            writer.writerow(
                {
                    "reference_num": release.get("reference_num", ""),
                    "name": release.get("name", ""),
                    "release_date": release.get("release_date", ""),
                    "released": release.get("released", False),
                    "created_at": release.get("created_at", ""),
                    "url": release.get("url", ""),
                }
            )

    print(f"Exported {len(releases)} releases to {output_file}")


def main():
    """Main entry point."""
    print("Aha.io Data Export Tool")
    print("=" * 40)

    # Get credentials from environment
    subdomain, api_key = get_credentials()

    # Create timestamp for filenames
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Initialize the client
    print(f"\nConnecting to {subdomain}.aha.io...")
    aha = AhaV1(subdomain, api_key)

    # Export features
    export_features_to_csv(aha, f"features_{timestamp}.csv")

    # Export ideas
    export_ideas_to_csv(aha, f"ideas_{timestamp}.csv")

    # Get products and export releases for the first one
    products = aha.query("products")
    if products:
        first_product_id = products[0].get("reference_prefix")
        if first_product_id:
            export_releases_to_csv(
                aha, first_product_id, f"releases_{first_product_id}_{timestamp}.csv"
            )

    print("\nExport complete!")


if __name__ == "__main__":
    main()
