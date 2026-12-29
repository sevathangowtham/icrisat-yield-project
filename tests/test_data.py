import pytest

from src.data import load_config, load_raw, build_rice_table


@pytest.fixture(scope="module")
def rice_and_config():
    config = load_config()
    return build_rice_table(load_raw(), config), config


def test_row_count(rice_and_config):
    rice, _ = rice_and_config
    assert len(rice) == 11944


def test_no_repeated_district_year(rice_and_config):
    rice, config = rice_and_config
    pairs = [config["district_column"], config["year_column"]]
    assert rice.duplicated(subset=pairs).sum() == 0
