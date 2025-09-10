import os

# API Key should be set via environment variable for security
# Example: set PAGESPEED_API_KEY=your_key
PAGESPEED_API_KEY: str = os.getenv("PAGESPEED_API_KEY", "SUA-CHAVE-API")

# Default strategy for PageSpeed Insights API
PAGESPEED_STRATEGY: str = os.getenv("PAGESPEED_STRATEGY", "mobile")

# CSV defaults
CSV_FILENAME: str = os.getenv("CSV_FILENAME", "sheets/SUAPLANILHA.csv")
CSV_LINK_COLUMN: str = os.getenv("CSV_LINK_COLUMN", "Link")
