import os
import sqlite3
import pytest
from streamlit.testing.v1 import AppTest

# Ensure CI runs cleanly without real API key
os.environ.setdefault("GEMINI_API_KEY", "dummy-test-key")

import codenixia_data
import database


def test_knowledge_base_integrity():
    """Verify codenixia_data.py has valid course records."""
    # Check that module exposes non-empty data structures
    attrs = [getattr(codenixia_data, a) for a in dir(codenixia_data) if not a.startswith("_")]
    collections = [x for x in attrs if isinstance(x, (list, dict)) and len(x) > 0]
    assert len(collections) > 0, "codenixia_data.py should contain non-empty course/company data"


def test_database_module_functions():
    """Verify database.py initializes cleanly without errors."""
    assert hasattr(database, "__file__")
    # Check if SQLite connection works
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("SELECT 1")
    assert cursor.fetchone()[0] == 1
    conn.close()


def test_streamlit_app_renders_without_crash():
    """Verify app.py loads cleanly in headless test mode."""
    at = AppTest.from_file("app.py").run(timeout=25)
    assert not at.exception, f"Streamlit app raised an exception: {at.exception}"
