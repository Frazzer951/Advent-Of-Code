import pytest

from adventofcode.scripts.generate_readme import (
    PartStatus,
    _count_stars,
    _create_year_overview,
    _find_completed_days,
    _OutcomeCollector,
    aggregate_outcomes,
    parse_node_id,
    parse_test_file,
)

FILE_2015_01 = "tests/adventofcode/year_2015/test_day_01_2015.py"


@pytest.mark.parametrize(
    ["nodeid", "expected"],
    [
        (f"{FILE_2015_01}::test_part_one", (2015, 1, "part_one")),
        (f"{FILE_2015_01}::test_part_two[(())-0]", (2015, 1, "part_two")),
        ("tests/adventofcode/year_2021/test_day_13_2021.py::test_part_one[line0-17]", (2021, 13, "part_one")),
        (f"{FILE_2015_01}::test_part_one_helper", None),
        (f"{FILE_2015_01}::test_decode", None),
        ("tests/adventofcode/util/test_math_helpers.py::test_part_one", None),
        (FILE_2015_01, None),
        (f"tests/adventofcode/scripts/test_generate_readme.py::test_parse_node_id[{FILE_2015_01}::test_part_two[x]]", None),
        ("tests/adventofcode/year_2015/test_day_01_2015.py.bak::test_part_one", None),
    ],
)
def test_parse_node_id(nodeid, expected):
    assert parse_node_id(nodeid) == expected


def test_parse_test_file():
    assert parse_test_file(FILE_2015_01) == (2015, 1)
    assert parse_test_file("tests/adventofcode/util/test_math_helpers.py") is None


@pytest.mark.parametrize(
    ["outcomes", "expected"],
    [
        (["passed", "passed"], PartStatus.PASS),
        (["passed", "failed"], PartStatus.FAIL),
        (["failed", "passed"], PartStatus.FAIL),
        (["skipped", "passed"], PartStatus.PASS),
        (["skipped", "failed"], PartStatus.FAIL),
        (["skipped", "skipped"], PartStatus.MISSING),
    ],
)
def test_aggregate_outcomes(outcomes, expected):
    cases = [(f"{FILE_2015_01}::test_part_one[case{i}]", outcome) for i, outcome in enumerate(outcomes)]
    assert aggregate_outcomes(cases) == {(2015, 1, "part_one"): expected}


def test_aggregate_outcomes_ignores_other_tests():
    cases = [
        (f"{FILE_2015_01}::test_decode", "failed"),
        (f"{FILE_2015_01}::test_part_two", "passed"),
    ]
    assert aggregate_outcomes(cases) == {(2015, 1, "part_two"): PartStatus.PASS}


def make_test_report(nodeid, when, outcome, wasxfail=False):
    report = pytest.TestReport(nodeid, ("", 0, ""), {}, outcome, None, when)
    if wasxfail:
        report.wasxfail = ""
    return report


def make_collect_report(nodeid, outcome):
    return pytest.CollectReport(nodeid, outcome, None, [])


@pytest.mark.parametrize(
    ["reports", "expected"],
    [
        ([("setup", "passed"), ("call", "passed"), ("teardown", "passed")], "passed"),
        ([("setup", "passed"), ("call", "failed"), ("teardown", "passed")], "failed"),
        ([("setup", "failed"), ("teardown", "passed")], "failed"),
        ([("setup", "passed"), ("call", "passed"), ("teardown", "failed")], "failed"),
        ([("setup", "skipped"), ("teardown", "passed")], "skipped"),
        ([("setup", "passed"), ("call", "skipped", True), ("teardown", "passed")], "skipped"),
        ([("setup", "passed"), ("call", "passed", True), ("teardown", "passed")], "skipped"),
    ],
)
def test_collector_case_outcome(reports, expected):
    collector = _OutcomeCollector()
    nodeid = f"{FILE_2015_01}::test_part_one"
    for when, outcome, *xfail in reports:
        collector.pytest_runtest_logreport(make_test_report(nodeid, when, outcome, *xfail))
    assert collector.outcomes == {nodeid: expected}


def test_collector_marks_collection_errors_failed():
    collector = _OutcomeCollector()
    collector.pytest_collectreport(make_collect_report(FILE_2015_01, "failed"))
    collector.pytest_collectreport(make_collect_report("tests/adventofcode/util", "failed"))
    collector.pytest_collectreport(make_collect_report(f"{FILE_2015_01}::TestThing", "failed"))
    assert aggregate_outcomes(collector.outcomes.items()) == {
        (2015, 1, "part_one"): PartStatus.FAIL,
        (2015, 1, "part_two"): PartStatus.FAIL,
    }


def test_find_completed_days_defaults_to_missing(mocker):
    mocker.patch("adventofcode.scripts.generate_readme.get_full_year_paths", return_value=["year_2015"])
    mocker.patch("adventofcode.scripts.generate_readme.get_full_day_paths", return_value=["day_01_2015.py"])
    mocker.patch("adventofcode.scripts.generate_readme.clean_year", return_value=2015)
    mocker.patch("adventofcode.scripts.generate_readme.clean_day", return_value=1)

    found = _find_completed_days({(2015, 1, "part_one"): PartStatus.FAIL})

    assert found == {2015: {1: {"part_one": PartStatus.FAIL, "part_two": PartStatus.MISSING}}}


def test_count_stars_and_overview():
    found = {
        2015: {
            1: {"part_one": PartStatus.PASS, "part_two": PartStatus.FAIL},
            2: {"part_one": PartStatus.PASS, "part_two": PartStatus.MISSING},
        },
        2016: {1: {"part_one": PartStatus.PASS, "part_two": PartStatus.PASS}},
    }

    assert _count_stars(found) == 4
    assert _create_year_overview(found[2015])[2:] == ["| 01 | ⭐️ | ❌ |", "| 02 | ⭐️ | ❔ |"]
