# Example Scripts

This directory contains example Python scripts demonstrating how to use the Aha.io API.

## Prerequisites

Install the required dependencies:

```bash
pip install ahapy requests
```

## Configuration

All scripts use environment variables for authentication. Set the following before running:

```bash
export AHA_SUBDOMAIN="your-subdomain"
export AHA_API_KEY="your-api-key"
```

Replace `your-subdomain` with your Aha.io subdomain (e.g., `mycompany` from `mycompany.aha.io`).

## Scripts

### basic_usage.py

Demonstrates basic API operations:
- Connecting to the API
- Listing products, features, and initiatives

```bash
python basic_usage.py
```

### export_to_csv.py

Exports data to CSV files:
- Features export
- Ideas export
- Releases export

```bash
python export_to_csv.py
```

### custom_client.py

Shows how to build a custom API client:
- Pagination handling
- Rate limiting
- Error handling

```bash
python custom_client.py
```

## Security Notes

- Never commit API keys to version control
- Use environment variables for credentials
- Consider using a `.env` file with a library like `python-dotenv`
