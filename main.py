from typing import List
import time
from csv_utils import load_links_from_csv
from pagespeed import run_pagespeed
from config import CSV_FILENAME, CSV_LINK_COLUMN, PAGESPEED_API_KEY


def main() -> None:
	# Load URLs from CSV
	try:
		urls: List[str] = load_links_from_csv(CSV_FILENAME, CSV_LINK_COLUMN)
	except Exception as exc:
		print(f"Erro ao ler CSV: {exc}")
		return

	if not urls:
		print("Nenhuma URL encontrada no CSV.")
		return

	print("URLs encontradas no CSV:")
	for url in urls:
		print(url)

	if not PAGESPEED_API_KEY:
		print("Atenção: PAGESPEED_API_KEY não definido. A API pode limitar chamadas.")

	print("\nPageSpeed (apenas Performance e FCP):")
	for url in urls:
		mobile = run_pagespeed(url, strategy="mobile")
		desktop = run_pagespeed(url, strategy="desktop")

		print(f"\n{url}")
		if mobile.get("ok"):
			print(f"mobile  -> Performance: {mobile['performance']} | FCP: {mobile['fcp']}")
		else:
			print(f"mobile  -> Erro: {mobile.get('error')} (status: {mobile.get('status')})")

		if desktop.get("ok"):
			print(f"desktop -> Performance: {desktop['performance']} | FCP: {desktop['fcp']}")
		else:
			print(f"desktop -> Erro: {desktop.get('error')} (status: {desktop.get('status')})")

		# Pequena pausa para evitar rate limiting/timeouts em sequência
		time.sleep(1.0)


if __name__ == "__main__":
	main()
