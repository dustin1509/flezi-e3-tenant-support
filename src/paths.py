"""Project paths. Kept apart from config.py so plain modules and tests can
import them without loading settings."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DOCS_DIR = DATA_DIR / "raw"
INDEX_DIR = DATA_DIR / "index"
TICKETS_FILE = DATA_DIR / "tickets.json"
MANIFEST_FILE = DATA_DIR / "manifest.csv"
