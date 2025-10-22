"""Pytest configuration and shared fixtures."""
import pytest
from pathlib import Path


@pytest.fixture
def project_root():
    """Return the project root directory."""
    return Path(__file__).parent.parent


@pytest.fixture
def data_dir(project_root):
    """Return the data directory path."""
    return project_root / "data"


@pytest.fixture
def raw_data_dir(data_dir):
    """Return the raw data directory path."""
    return data_dir / "raw"


@pytest.fixture
def processed_data_dir(data_dir):
    """Return the processed data directory path."""
    return data_dir / "processed"


@pytest.fixture
def sample_market_data():
    """Return sample market data for testing."""
    import pandas as pd
    return pd.DataFrame({
        'date': pd.date_range('2024-01-01', periods=10),
        'price': [100, 102, 101, 103, 105, 104, 106, 108, 107, 109],
        'volume': [1000, 1100, 950, 1200, 1300, 1250, 1400, 1500, 1450, 1600],
        'high': [101, 103, 102, 104, 106, 105, 107, 109, 108, 110],
        'low': [99, 101, 100, 102, 104, 103, 105, 107, 106, 108],
    })
