# Aha.io API Helper

> **Disclaimer:** This repository is not officially associated with [Aha.io](https://aha.io). For official API documentation, please visit [https://aha.io/api](https://aha.io/api).

A community-maintained collection of resources, examples, and tools for extracting and working with data from the Aha.io product management platform.

## Table of Contents

- [Getting Started](#getting-started)
- [Authentication](#authentication)
- [API Endpoints Reference](#api-endpoints-reference)
- [Using the Postman Collection](#using-the-postman-collection)
- [Python Examples](#python-examples)
- [cURL Examples](#curl-examples)
- [Pagination](#pagination)
- [Error Handling](#error-handling)
- [Common Use Cases](#common-use-cases)
- [Contributing](#contributing)

## Getting Started

### Prerequisites

- An Aha.io account with API access
- Your Aha.io subdomain (e.g., `yourcompany` from `yourcompany.aha.io`)
- An API key (see [Authentication](#authentication))

### Base URL

All API requests use the following base URL format:

```
https://{your-subdomain}.aha.io/api/v1/
```

## Authentication

Aha.io uses Bearer token authentication. You can generate an API key from your Aha.io account:

1. Log in to your Aha.io account
2. Navigate to **Settings > Account > API keys**
3. Click **Generate new API key**
4. Copy and securely store your key

### Using Your API Key

Include your API key in the `Authorization` header:

```
Authorization: Bearer your_api_key_here
```

## API Endpoints Reference

### Products

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/products` | GET | List all products |
| `/products/{product_id}` | GET | Get a specific product |
| `/products/{product_id}/competitors` | GET | List competitors for a product |
| `/products/{product_id}/personas` | GET | List personas for a product |
| `/products/{product_id}/releases` | GET | List releases for a product |
| `/products/{product_id}/features` | GET | List features for a product |
| `/products/{product_id}/ideas` | GET | List ideas for a product |

### Features

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/features` | GET | List all features |
| `/features/{feature_id}` | GET | Get a specific feature |
| `/features/{feature_id}/requirements` | GET | List requirements for a feature |

### Initiatives

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/initiatives` | GET | List all initiatives |
| `/initiatives/{initiative_id}` | GET | Get a specific initiative |

### Epics

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/epics` | GET | List all epics |
| `/epics/{epic_id}` | GET | Get a specific epic |

### Ideas

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/ideas` | GET | List all ideas |
| `/ideas/{idea_id}` | GET | Get a specific idea |

### Releases

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/releases/{release_id}` | GET | Get a specific release |
| `/releases/{release_id}/release_phases` | GET | List phases for a release |
| `/releases/{release_id}/features` | GET | List features for a release |

### Goals & Strategy

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/goals` | GET | List all goals |
| `/goals/{goal_id}` | GET | Get a specific goal |
| `/strategy_visions` | GET | List all strategic visions |
| `/strategy_models` | GET | List all strategic models |
| `/strategy_positions` | GET | List all strategic positions |

### Users

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/users` | GET | List all users |
| `/users/{user_id}` | GET | Get a specific user |

### Custom Reports

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/bookmarks/custom_pivots/{pivot_id}?view=list` | GET | Get list view of a saved report |
| `/bookmarks/custom_pivots/{pivot_id}?view=pivot` | GET | Get pivot view of a saved report |

## Using the Postman Collection

### Import the Collection

1. Open Postman
2. Click **Import** in the top left
3. Select the `aha_io_postman_collection.json` file from this repository
4. The collection will appear in your sidebar

### Configure Environment Variables

After importing, set up your environment:

1. Click the **Environments** tab in Postman
2. Create a new environment (e.g., "Aha.io Production")
3. Add the following variables:

| Variable | Value | Description |
|----------|-------|-------------|
| `aha_subdomain` | `yourcompany` | Your Aha.io subdomain |
| `aha_api_key` | `your_api_key` | Your API key |
| `product_id` | `PROD` | Default product reference |

4. Select your environment from the dropdown before making requests

### Configure Authentication

The collection uses Bearer token authentication:

1. Click on the collection name in the sidebar
2. Go to the **Authorization** tab
3. Select **Bearer Token** as the type
4. Enter your API key or use `{{aha_api_key}}` variable

## Python Examples

### Installation

Install the `ahapy` library:

```bash
pip install ahapy
```

Or install with requests for custom implementations:

```bash
pip install requests
```

### Using ahapy Library

```python
from ahapy import AhaV1

# Initialize the client
aha = AhaV1('your-subdomain', 'your-api-key')

# Get all initiatives
initiatives = aha.query('initiatives')
for initiative in initiatives:
    print(f"Initiative: {initiative['name']}")

# Get all products
products = aha.query('products')
for product in products:
    print(f"Product: {product['name']} ({product['reference_prefix']})")

# Get features for a specific product
features = aha.query('products/PROD/features')
for feature in features:
    print(f"Feature: {feature['reference_num']} - {feature['name']}")
```

### Custom Implementation with Requests

```python
import requests

class AhaClient:
    def __init__(self, subdomain, api_key):
        self.base_url = f"https://{subdomain}.aha.io/api/v1"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

    def get(self, endpoint, params=None):
        """Make a GET request to the Aha.io API."""
        url = f"{self.base_url}/{endpoint}"
        response = requests.get(url, headers=self.headers, params=params)
        response.raise_for_status()
        return response.json()

    def get_all_pages(self, endpoint, params=None):
        """Fetch all pages of a paginated endpoint."""
        if params is None:
            params = {}

        all_results = []
        page = 1

        while True:
            params['page'] = page
            data = self.get(endpoint, params)

            # Handle different response structures
            if isinstance(data, dict):
                # Get the main data key (usually plural of resource)
                for key in data:
                    if isinstance(data[key], list):
                        all_results.extend(data[key])
                        break

                # Check for pagination info
                pagination = data.get('pagination', {})
                if page >= pagination.get('total_pages', 1):
                    break
            else:
                all_results.extend(data)
                break

            page += 1

        return all_results

# Usage
client = AhaClient('your-subdomain', 'your-api-key')

# Get all features with pagination
all_features = client.get_all_pages('features')
print(f"Total features: {len(all_features)}")

# Get a specific feature
feature = client.get('features/PROD-123')
print(f"Feature: {feature['feature']['name']}")
```

### Export Features to CSV

```python
import csv
from ahapy import AhaV1

def export_features_to_csv(subdomain, api_key, output_file='features.csv'):
    """Export all features to a CSV file."""
    aha = AhaV1(subdomain, api_key)
    features = aha.query('features')

    if not features:
        print("No features found")
        return

    # Define CSV columns
    fieldnames = ['reference_num', 'name', 'workflow_status', 'created_at', 'updated_at']

    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, extrasaction='ignore')
        writer.writeheader()

        for feature in features:
            writer.writerow({
                'reference_num': feature.get('reference_num', ''),
                'name': feature.get('name', ''),
                'workflow_status': feature.get('workflow_status', {}).get('name', ''),
                'created_at': feature.get('created_at', ''),
                'updated_at': feature.get('updated_at', '')
            })

    print(f"Exported {len(features)} features to {output_file}")

# Run export
export_features_to_csv('your-subdomain', 'your-api-key')
```

## cURL Examples

### List All Products

```bash
curl -X GET "https://your-subdomain.aha.io/api/v1/products" \
  -H "Authorization: Bearer your_api_key" \
  -H "Content-Type: application/json"
```

### Get a Specific Feature

```bash
curl -X GET "https://your-subdomain.aha.io/api/v1/features/PROD-123" \
  -H "Authorization: Bearer your_api_key" \
  -H "Content-Type: application/json"
```

### List Features with Pagination

```bash
curl -X GET "https://your-subdomain.aha.io/api/v1/features?page=1&per_page=50" \
  -H "Authorization: Bearer your_api_key" \
  -H "Content-Type: application/json"
```

### Get Features for a Product

```bash
curl -X GET "https://your-subdomain.aha.io/api/v1/products/PROD/features" \
  -H "Authorization: Bearer your_api_key" \
  -H "Content-Type: application/json"
```

## Pagination

Most list endpoints support pagination with the following query parameters:

| Parameter | Default | Description |
|-----------|---------|-------------|
| `page` | 1 | Page number to retrieve |
| `per_page` | 30 | Number of records per page (max: 200) |

### Response Format

Paginated responses include pagination metadata:

```json
{
  "features": [...],
  "pagination": {
    "total_records": 150,
    "total_pages": 5,
    "current_page": 1
  }
}
```

### Iterating Through Pages

```bash
# Page 1
curl "https://your-subdomain.aha.io/api/v1/features?page=1&per_page=50" \
  -H "Authorization: Bearer your_api_key"

# Page 2
curl "https://your-subdomain.aha.io/api/v1/features?page=2&per_page=50" \
  -H "Authorization: Bearer your_api_key"
```

## Error Handling

### Common HTTP Status Codes

| Code | Description | Common Cause |
|------|-------------|--------------|
| 200 | Success | Request completed successfully |
| 401 | Unauthorized | Invalid or missing API key |
| 403 | Forbidden | API key lacks required permissions |
| 404 | Not Found | Resource doesn't exist or wrong endpoint |
| 422 | Unprocessable Entity | Invalid request parameters |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Server-side issue |

### Rate Limiting

Aha.io implements rate limiting. If you receive a 429 response:

1. Check the `Retry-After` header for wait time
2. Implement exponential backoff in your code
3. Consider caching frequently accessed data

### Error Response Format

```json
{
  "error": "Not found",
  "message": "The requested resource could not be found"
}
```

## Common Use Cases

### Export Roadmap Data

```python
from ahapy import AhaV1
import json

aha = AhaV1('your-subdomain', 'your-api-key')

# Get all products
products = aha.query('products')

roadmap_data = []
for product in products:
    product_id = product['reference_prefix']

    # Get releases for each product
    releases = aha.query(f'products/{product_id}/releases')

    roadmap_data.append({
        'product': product['name'],
        'releases': releases
    })

# Save to JSON
with open('roadmap_export.json', 'w') as f:
    json.dump(roadmap_data, f, indent=2)
```

### Sync Features with External System

```python
from ahapy import AhaV1

def sync_features(subdomain, api_key, last_sync_date):
    """Get features updated since last sync."""
    aha = AhaV1(subdomain, api_key)

    # Get all features
    features = aha.query('features')

    # Filter by update date
    updated_features = [
        f for f in features
        if f.get('updated_at', '') > last_sync_date
    ]

    return updated_features

# Get features updated in the last day
from datetime import datetime, timedelta
yesterday = (datetime.now() - timedelta(days=1)).isoformat()
recent_features = sync_features('your-subdomain', 'your-api-key', yesterday)
```

### Generate Feature Report

```python
from ahapy import AhaV1
from collections import Counter

def generate_status_report(subdomain, api_key):
    """Generate a summary report of feature statuses."""
    aha = AhaV1(subdomain, api_key)
    features = aha.query('features')

    # Count by status
    status_counts = Counter(
        f.get('workflow_status', {}).get('name', 'Unknown')
        for f in features
    )

    print("Feature Status Report")
    print("=" * 40)
    for status, count in status_counts.most_common():
        print(f"{status}: {count}")
    print(f"\nTotal Features: {len(features)}")

generate_status_report('your-subdomain', 'your-api-key')
```

## Resources

- [Official Aha.io API Documentation](https://aha.io/api)
- [ahapy Python Library](https://pypi.org/project/ahapy/)
- [ahapy GitHub Repository](https://github.com/henkhaus/ahapy)

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

This project is provided as-is for educational purposes. See the [LICENSE](LICENSE) file for details.
