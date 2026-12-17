from __future__ import absolute_import

import pytest

pytestmark = pytest.mark.unit

import datetime
import urllib.error
from types import SimpleNamespace
from unittest.mock import patch

from runtime_eol_report import (
    _build_rows,
    _judge,
    _planned_end_of_support,
    generate_runtime_eol_report,
)
from utils import get_semver

TODAY = datetime.date(2026, 12, 3)

EOL_DATA = {
    "python": [{"cycle": "3.12", "eol": "2028-10-31"}],
    "nodejs": [{"cycle": "20", "eol": "2026-04-30"}, {"cycle": "22", "eol": "2027-04-30"}],
    "openssl": [{"cycle": "3.5", "eol": "2030-04-08"}, {"cycle": "3.6", "eol": "2026-11-01"}],
    "numpy": [{"cycle": "2.2", "eol": False}],
    "ubuntu": [{"cycle": "24.04", "eol": "2029-05-31"}],
}


def _fake_fetch(url):
    product = url.rsplit("/", 1)[1].removesuffix(".json")
    return EOL_DATA[product]


def _write_env_out(path, packages):
    lines = ["# This file may be used to create an environment using:", "@EXPLICIT"]
    for name, version in packages.items():
        lines.append(f"https://conda.anaconda.org/conda-forge/linux-64/{name}-{version}-h1234567_0.conda#abc")
    path.write_text("\n".join(lines) + "\n")


def _rows_by_runtime(rows):
    return {row["runtime"]: row for row in rows}


def test_judge_statuses():
    end_of_support = datetime.date(2027, 6, 3)
    assert _judge(datetime.date(2026, 4, 30), end_of_support, TODAY) == "EXPIRED"
    assert _judge(datetime.date(2027, 4, 30), end_of_support, TODAY) == "RISK"
    assert _judge(datetime.date(2028, 10, 31), end_of_support, TODAY) == "OK"
    assert _judge(None, end_of_support, TODAY) == "OK"


def test_planned_end_of_support_reads_support_policy(tmp_path):
    policy = tmp_path / "support_policy.md"
    policy.write_text(
        "| 4.7.x         | public.ecr.aws/sagemaker/sagemaker-distribution:4.7-cpu  |  May 3rd, 2027   |\n"
    )

    date, source = _planned_end_of_support(get_semver("4.7.2"), TODAY, str(policy))

    assert date == datetime.date(2027, 5, 3)
    assert source == "support_policy.md"


def test_planned_end_of_support_estimates_unlisted_versions(tmp_path):
    policy = tmp_path / "support_policy.md"
    policy.write_text("")

    assert _planned_end_of_support(get_semver("4.8.0"), TODAY, str(policy))[0] == datetime.date(2027, 6, 3)
    assert _planned_end_of_support(get_semver("6.0.0"), TODAY, str(policy))[0] == datetime.date(2027, 12, 3)


@patch("runtime_eol_report._fetch_json", side_effect=_fake_fetch)
def test_build_rows_flags_each_runtime_and_checks_both_images(mock_fetch, tmp_path):
    _write_env_out(
        tmp_path / "cpu.env.out", {"python": "3.12.15", "nodejs": "20.19.6", "openssl": "3.5.4", "numpy": "2.2.6"}
    )
    _write_env_out(
        tmp_path / "gpu.env.out",
        {"python": "3.12.15", "nodejs": "20.19.6", "openssl": "3.6.5", "numpy": "2.2.6", "cuda-version": "12.9"},
    )

    rows = _rows_by_runtime(_build_rows(get_semver("4.8.0"), str(tmp_path), datetime.date(2027, 6, 3), TODAY, cache={}))

    assert rows["nodejs"]["status"] == "EXPIRED"
    assert rows["python"]["status"] == "OK"
    assert rows["numpy"]["eol"] == "not set"
    assert rows["openssl (cpu)"]["status"] == "OK"
    assert rows["openssl (gpu)"]["status"] == "EXPIRED"
    assert rows["base image `ubuntu24.04`"]["status"] == "OK"
    assert rows["cuda (gpu)"]["status"] == "MANUAL"


@patch("runtime_eol_report._fetch_json", side_effect=urllib.error.URLError("network unreachable"))
def test_build_rows_reports_unknown_when_lookup_fails(mock_fetch, tmp_path):
    _write_env_out(tmp_path / "cpu.env.out", {"python": "3.12.15"})

    rows = _rows_by_runtime(_build_rows(get_semver("4.8.0"), str(tmp_path), datetime.date(2027, 6, 3), TODAY, cache={}))

    assert rows["python"]["status"].startswith("UNKNOWN")
    assert rows["gpu.env.out"]["status"].startswith("UNKNOWN")


@patch("runtime_eol_report._build_rows", side_effect=RuntimeError("boom"))
def test_generate_report_never_raises(mock_build_rows, capsys):
    generate_runtime_eol_report(SimpleNamespace(target_patch_version="4.8.0"))

    assert "Could not generate the runtime end-of-life report: boom" in capsys.readouterr().out
