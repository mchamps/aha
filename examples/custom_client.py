#!/usr/bin/env python3
"""
Custom Aha.io API client implementation using requests.

This script demonstrates how to:
- Build a custom API client
- Handle pagination properly
- Implement rate limiting
- Make authenticated requests

Prerequisites:
    pip install requests

Usage:
    Set environment variables:
        export AHA_SUBDOMAIN="your-subdomain"
        export AHA_API_KEY="your-api-key"

    Then run:
        python custom_client.py
"""

import os
import sys
import time

try:
    import requests
except ImportError:
    print("Error: requests library not installed.")
    print("Install it with: pip install requests")
    sys.exit(1)


class AhaClient:
    """Custom Aha.io API client with pagination and rate limiting support."""

    def __init__(self, subdomain, api_key, rate_limit_delay=0.5):
        """
        Initialize the Aha.io client.

        Args:
            subdomain: Your Aha.io subdomain (e.g., 'mycompany' from mycompany.aha.io)
            api_key: Your API key
            rate_limit_delay: Delay between requests to avoid rate limiting (seconds)
        """
        self.base_url = f"https://{subdomain}.aha.io/api/v1"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        self.rate_limit_delay = rate_limit_delay
        self._last_request_time = 0

    def _rate_limit(self):
        """Implement rate limiting between requests."""
        elapsed = time.time() - self._last_request_time
        if elapsed < self.rate_limit_delay:
            time.sleep(self.rate_limit_delay - elapsed)
        self._last_request_time = time.time()

    def get(self, endpoint, params=None):
        """
        Make a GET request to the Aha.io API.

        Args:
            endpoint: API endpoint (e.g., 'features', 'products')
            params: Optional query parameters

        Returns:
            JSON response data

        Raises:
            requests.HTTPError: If the request fails
        """
        self._rate_limit()

        url = f"{self.base_url}/{endpoint}"
        response = requests.get(url, headers=self.headers, params=params)

        # Handle rate limiting
        if response.status_code == 429:
            retry_after = int(response.headers.get("Retry-After", 60))
            print(f"Rate limited. Waiting {retry_after} seconds...")
            time.sleep(retry_after)
            return self.get(endpoint, params)

        response.raise_for_status()
        return response.json()

    def get_all_pages(self, endpoint, params=None, max_pages=None):
        """
        Fetch all pages of a paginated endpoint.

        Args:
            endpoint: API endpoint
            params: Optional query parameters
            max_pages: Maximum number of pages to fetch (None for all)

        Returns:
            List of all records across all pages
        """
        if params is None:
            params = {}

        all_results = []
        page = 1

        while True:
            if max_pages and page > max_pages:
                break

            params["page"] = page
            print(f"Fetching page {page}...")

            data = self.get(endpoint, params)

            # Handle different response structures
            if isinstance(data, dict):
                # Find the data array (usually plural of resource name)
                data_key = None
                for key in data:
                    if isinstance(data[key], list):
                        data_key = key
                        break

                if data_key:
                    records = data[data_key]
                    all_results.extend(records)

                    # Check for pagination info
                    pagination = data.get("pagination", {})
                    total_pages = pagination.get("total_pages", 1)

                    if page >= total_pages:
                        break
                else:
                    break
            else:
                all_results.extend(data)
                break

            page += 1

        return all_results

    def get_feature(self, feature_ref):
        """
        Get a specific feature by reference number.

        Args:
            feature_ref: Feature reference (e.g., 'PROD-123')

        Returns:
            Feature data dictionary
        """
        data = self.get(f"features/{feature_ref}")
        return data.get("feature", data)

    def get_product_features(self, product_id):
        """
        Get all features for a specific product.

        Args:
            product_id: Product reference prefix (e.g., 'PROD')

        Returns:
            List of features
        """
        return self.get_all_pages(f"products/{product_id}/features")

    def get_product_releases(self, product_id):
        """
        Get all releases for a specific product.

        Args:
            product_id: Product reference prefix

        Returns:
            List of releases
        """
        data = self.get(f"products/{product_id}/releases")
        return data.get("releases", [])


def get_credentials():
    """Get API credentials from environment variables."""
    subdomain = os.environ.get("AHA_SUBDOMAIN")
    api_key = os.environ.get("AHA_API_KEY")

    if not subdomain or not api_key:
        print("Error: Missing environment variables.")
        print("Please set AHA_SUBDOMAIN and AHA_API_KEY")
        sys.exit(1)

    return subdomain, api_key


def main():
    """Main entry point demonstrating custom client usage."""
    print("Aha.io Custom Client Example")
    print("=" * 40)

    # Get credentials
    subdomain, api_key = get_credentials()

    # Initialize custom client
    print(f"\nConnecting to {subdomain}.aha.io...")
    client = AhaClient(subdomain, api_key)

    # Fetch products
    print("\n--- Products ---")
    products_data = client.get("products")
    products = products_data.get("products", [])

    for product in products[:5]:
        print(f"  - {product.get('name')} ({product.get('reference_prefix')})")

    # Fetch all features with pagination
    print("\n--- Features (with pagination) ---")
    all_features = client.get_all_pages("features", max_pages=3)
    print(f"Fetched {len(all_features)} features")

    # Show first 5 features
    for feature in all_features[:5]:
        print(f"  - [{feature.get('reference_num')}] {feature.get('name')}")

    # Get features for first product
    if products:
        product_id = products[0].get("reference_prefix")
        print(f"\n--- Features for {product_id} ---")
        product_features = client.get_product_features(product_id)
        print(f"Found {len(product_features)} features")

    print("\nDone!")


if __name__ == "__main__":
    main()
