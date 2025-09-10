from typing import Any, Dict, Optional
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from config import PAGESPEED_API_KEY, PAGESPEED_STRATEGY

API_ENDPOINT = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"


def _build_session() -> requests.Session:
	"""Create a requests session with retry/backoff for transient errors."""
	retry = Retry(
		total=3,
		read=3,
		connect=3,
		backoff_factor=1.0,
		status_forcelist=[429, 500, 502, 503, 504],
		allowed_methods=["GET"],
	)
	session = requests.Session()
	session.mount("https://", HTTPAdapter(max_retries=retry))
	session.mount("http://", HTTPAdapter(max_retries=retry))
	return session


_session = _build_session()


def run_pagespeed(url: str, strategy: Optional[str] = None, timeout_seconds: int = 90) -> Dict[str, Any]:
	"""Call PageSpeed Insights API and return parsed metrics or error info."""
	used_strategy = (strategy or PAGESPEED_STRATEGY).lower()
	params = {
		"url": url,
		"strategy": used_strategy,
	}
	if PAGESPEED_API_KEY:
		params["key"] = PAGESPEED_API_KEY

	try:
		response = _session.get(API_ENDPOINT, params=params, timeout=timeout_seconds)
		data = response.json()
	except requests.exceptions.Timeout as exc:
		return {"ok": False, "status": None, "error": f"timeout: {exc}"}
	except requests.exceptions.RequestException as exc:
		return {"ok": False, "status": None, "error": f"request_error: {exc}"}
	except ValueError as exc:
		return {"ok": False, "status": None, "error": f"json_decode_error: {exc}"}

	if response.status_code != 200 or "lighthouseResult" not in data:
		return {"ok": False, "status": response.status_code, "error": data.get("error", data)}

	result = data["lighthouseResult"]
	categories = result.get("categories", {})
	audits = result.get("audits", {})

	metrics = {
		"ok": True,
		"status": response.status_code,
		"performance": (categories.get("performance", {}).get("score") or 0) * 100,
		"lcp": audits.get("largest-contentful-paint", {}).get("displayValue"),
		"fcp": audits.get("first-contentful-paint", {}).get("displayValue"),
		"cls": audits.get("cumulative-layout-shift", {}).get("displayValue"),
		"tbt": audits.get("total-blocking-time", {}).get("displayValue"),
	}
	return metrics
