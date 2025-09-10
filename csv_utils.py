import csv
from typing import List
from config import CSV_FILENAME, CSV_LINK_COLUMN


def load_links_from_csv(csv_path: str | None = None, link_column: str | None = None) -> List[str]:
	"""Load non-empty links from the given CSV file and column name.

	Args:
		csv_path: Optional path to the CSV file. Defaults to CSV_FILENAME.
		link_column: Optional column name for links. Defaults to CSV_LINK_COLUMN.

	Returns:
		List of non-empty link strings.
	"""
	path = csv_path or CSV_FILENAME
	column = link_column or CSV_LINK_COLUMN
	links: List[str] = []
	with open(path, newline='', encoding='utf-8') as f:
		reader = csv.DictReader(f)
		if reader.fieldnames and column not in reader.fieldnames:
			raise ValueError(f"Coluna '{column}' não encontrada no CSV. Cabeçalhos: {reader.fieldnames}")
		for row in reader:
			value = (row.get(column) or "").strip()
			if value:
				links.append(value)
	return links
