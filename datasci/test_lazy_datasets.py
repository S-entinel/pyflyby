"""Tests for the lazy_datasets IPython extension."""

from   pathlib                  import Path

import pytest

import lazy_datasets


@pytest.fixture
def registrations(monkeypatch):
    """Record what would be registered with pyflyby, without needing IPython."""
    recorded = {}
    monkeypatch.setattr(lazy_datasets, "add_import", recorded.__setitem__)
    return recorded


def load(source: str, name: str):
    """Run generated loader source and return the dataset it defines."""
    namespace: dict = {}
    exec(source, namespace)
    return namespace[name]


@pytest.mark.parametrize(
    "stem, expected",
    [
        ("sales", "sales_df"),
        ("web-traffic", "web_traffic_df"),
        ("2025 orders", "data_2025_orders_df"),
        ("___", "data_df"),
    ],
)
def test_variable_name(stem, expected):
    assert lazy_datasets.variable_name(stem) == expected


def test_registers_only_csv_files(tmp_path: Path, registrations):
    (tmp_path / "a.csv").write_text("x\n1\n")
    (tmp_path / "B.CSV").write_text("x\n1\n")
    (tmp_path / "notes.txt").write_text("ignored")
    (tmp_path / "folder.csv").mkdir()

    lazy_datasets.register_datasets(tmp_path)

    assert sorted(registrations) == ["B_df", "a_df"]


def test_name_clash_keeps_first_file(tmp_path: Path, registrations, capsys):
    (tmp_path / "web-traffic.csv").write_text("x\n1\n")
    (tmp_path / "web_traffic.csv").write_text("x\n2\n")

    lazy_datasets.register_datasets(tmp_path)

    frame = load(registrations["web_traffic_df"], "web_traffic_df")
    assert frame.x.tolist() == [1]
    assert "Skipped web_traffic.csv" in capsys.readouterr().out


def test_loader_parses_date_columns(tmp_path: Path, registrations):
    (tmp_path / "o's.csv").write_text(
        "date,ship_date,update\n2026-01-02,soon,2026-01-02\n")

    lazy_datasets.register_datasets(tmp_path)

    frame = load(registrations["o_s_df"], "o_s_df")
    assert frame["date"].dtype.kind == "M"
    assert frame["ship_date"].tolist() == ["soon"]
    assert frame["update"].tolist() == ["2026-01-02"]
