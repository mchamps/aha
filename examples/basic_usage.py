#!/usr/bin/env python3
"""
Basic usage example for the Aha.io API using the ahapy library.

This script demonstrates how to:
- Connect to the Aha.io API
- Fetch products, features, and initiatives
- Handle basic API responses

Prerequisites:
    pip install ahapy

Usage:
    Set environment variables:
        export AHA_SUBDOMAIN="your-subdomain"
        export AHA_API_KEY="your-api-key"

    Then run:
        python basic_usage.py
"""

import os
import sys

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
        print()
        print("Example:")
        print('  export AHA_SUBDOMAIN="your-subdomain"')
        print('  export AHA_API_KEY="your-api-key"')
        sys.exit(1)

    return subdomain, api_key


def list_products(aha):
    """List all products in the account."""
    print("\n=== Products ===")
    products = aha.query("products")

    if not products:
        print("No products found.")
        return

    for product in products:
        print(f"  - {product.get('name')} ({product.get('reference_prefix')})")

    print(f"\nTotal: {len(products)} products")


def list_features(aha, limit=10):
    """List features (limited to avoid long output)."""
    print(f"\n=== Features (first {limit}) ===")
    features = aha.query("features")

    if not features:
        print("No features found.")
        return

    for feature in features[:limit]:
        ref = feature.get("reference_num", "N/A")
        name = feature.get("name", "Untitled")
        status = feature.get("workflow_status", {}).get("name", "Unknown")
        print(f"  - [{ref}] {name} ({status})")

    print(f"\nShowing {min(limit, len(features))} of {len(features)} total features")


def list_initiatives(aha):
    """List all initiatives."""
    print("\n=== Initiatives ===")
    initiatives = aha.query("initiatives")

    if not initiatives:
        print("No initiatives found.")
        return

    for initiative in initiatives:
        name = initiative.get("name", "Untitled")
        status = initiative.get("status", "Unknown")
        print(f"  - {name} ({status})")

    print(f"\nTotal: {len(initiatives)} initiatives")


def main():
    """Main entry point."""
    print("Aha.io API - Basic Usage Example")
    print("=" * 40)

    # Get credentials from environment
    subdomain, api_key = get_credentials()

    # Initialize the client
    print(f"\nConnecting to {subdomain}.aha.io...")
    aha = AhaV1(subdomain, api_key)

    # List various resources
    list_products(aha)
    list_features(aha)
    list_initiatives(aha)

    print("\nDone!")


if __name__ == "__main__":
    main()
