import os
import re
from collections.abc import Iterable
from enum import StrEnum

import pytest

from adventofcode.config import ROOT_DIR
from adventofcode.util.module_helpers import (
    clean_day,
    clean_year,
    get_full_day_paths,
    get_full_year_paths,
)


class PartStatus(StrEnum):
    PASS = "pass"
    FAIL = "fail"
    MISSING = "missing"


PART_MARKERS: dict[PartStatus, str] = {
    PartStatus.PASS: "⭐️",
    PartStatus.FAIL: "❌",
    PartStatus.MISSING: "❔",
}

PARTS = ("part_one", "part_two")

PartKey = tuple[int, int, str]
YearDayType = dict[int, dict[int, dict[str, PartStatus]]]

_TEST_FILE_RE = re.compile(r"(?:^|/)year_(\d{4})/test_day_(\d{2})_\d{4}\.py$")


def generate_readme():
    path = os.path.join(ROOT_DIR, "../../README.md")
    readme_file = os.path.abspath(path)

    with open(readme_file, encoding="UTF-8") as f:
        current_readme = f.read()

    found = _find_completed_days(_run_part_tests())

    readme = _replace_between_tags(
        current_readme,
        _create_completed_text(found),
        "<!-- start completed section -->",
        "<!-- end completed section -->",
    )

    star_count = _count_stars(found)
    readme = _update_stars(readme, star_count)

    with open(readme_file, "w", encoding="UTF-8") as f:
        f.write(readme)

    _update_stars_in_image(star_count)


def _replace_between_tags(string: str, content: str, start: str, end: str) -> str:
    content = "\n".join([start, content, end])

    return re.sub(
        pattern=rf"{start}.*?{end}",
        repl=content,
        string=string,
        flags=re.DOTALL,
    )


def _update_stars(readme: str, star_count: int) -> str:
    return re.sub(
        pattern=r"&message=\d+",
        repl=f"&message={star_count}",
        string=readme,
        flags=re.DOTALL,
    )


def _update_stars_in_image(star_count: int):
    image_dark = os.path.join(ROOT_DIR, "../../image_dark.svg")
    image_light = os.path.join(ROOT_DIR, "../../image_light.svg")
    content = f'				<span class="star-count">{star_count}</span>'

    with open(image_dark, encoding="UTF-8") as f:
        svg_content = f.read()

    svg_content = _replace_between_tags(svg_content, content, "<!-- start star count -->", "<!-- end star count -->")

    with open(image_dark, "w", encoding="UTF-8") as f:
        f.write(svg_content)

    with open(image_light, encoding="UTF-8") as f:
        svg_content = f.read()

    svg_content = _replace_between_tags(svg_content, content, "<!-- start star count -->", "<!-- end star count -->")

    with open(image_light, "w", encoding="UTF-8") as f:
        f.write(svg_content)


def _count_stars(found: YearDayType) -> int:
    return sum(_count_year_stars(days) for days in found.values())


def _count_year_stars(days: dict[int, dict[str, PartStatus]]) -> int:
    return sum(status is PartStatus.PASS for parts in days.values() for status in parts.values())


def _update_year_readme(year: int, found: dict[int, dict[str, PartStatus]]) -> None:
    header: list[str] = [f"# {year}"]

    days = found.keys()
    completed_parts = _count_year_stars(found)
    body: list[str] = [
        f"Solutions for {len(days)} {'day' if len(days) == 0 else 'days'} in {year} "
        f"with a total of {completed_parts} stars collected",
        "",
    ]

    body = body + _create_year_overview(found)
    year_readme_file = os.path.join(ROOT_DIR, f"year_{year}/README.md")
    text = header + body

    with open(year_readme_file, "w", encoding="UTF-8") as f:
        f.write("\n".join(text))
        f.write("\n")


def _create_year_overview(completed_days: dict[int, dict[str, PartStatus]], missing: bool = False) -> list[str]:
    text: list[str] = ["| day   | part one | part two |", "| :---: | :------: | :------: |"]

    if not missing:
        for day, parts in completed_days.items():
            part_one = PART_MARKERS[parts["part_one"]]
            part_two = PART_MARKERS[parts["part_two"]]
            text.append(f"| {day:02} | {part_one} | {part_two} |")
    else:
        for i in range(1, 25):
            if i not in completed_days:
                text.append(f"| {i:02} | ❌ | ❌ |")
            elif len(completed_days[i]) != 2:
                text.append(f"| {i:02} | ❌ | ❌ |")
        if 25 not in completed_days:
            text.append(f"| {25:02} | ❌ | – |")
    return text


def _create_completed_text(found: YearDayType) -> str:
    text = ["## Completed ⭐️"]
    for year, days in found.items():
        _update_year_readme(year, days)
        text.append(f"### {year}")
        text.append(f"<details><summary>Solutions for {year}</summary>")
        text.append("<p>")
        text.append("")  # whitespace required
        text = text + _create_year_overview(days)
        text.append("")  # whitespace required
        text.append("</p>")
        text.append("</details>")
        text.append("")  # whitespace required

    text.append("")

    text.append("## Missing ❌")
    for year, days in found.items():
        if len(days) != 25 or any(len(parts) != 2 for parts in days.values()):
            text.append(f"### {year}")
            text.append(f"<details><summary>Missing solutions for {year}</summary>")
            text.append("<p>")
            text.append("")  # whitespace required
            text = text + _create_year_overview(days, True)
            text.append("")  # whitespace required
            text.append("</p>")
            text.append("</details>")
            text.append("")  # whitespace required

    return "\n".join(text)


def parse_node_id(nodeid: str) -> PartKey | None:
    path, _, rest = nodeid.partition("::")
    func = rest.split("[", 1)[0]
    day = parse_test_file(path)
    if day is None or func.removeprefix("test_") not in PARTS:
        return None
    return *day, func.removeprefix("test_")


def parse_test_file(path: str) -> tuple[int, int] | None:
    file_match = _TEST_FILE_RE.search(path)
    if file_match is None:
        return None
    return int(file_match.group(1)), int(file_match.group(2))


def aggregate_outcomes(case_outcomes: Iterable[tuple[str, str]]) -> dict[PartKey, PartStatus]:
    """
    Folds per-case outcomes ("passed", "failed" or "skipped", keyed by node id) into one status per part:
    any failure is FAIL, otherwise at least one pass is PASS, otherwise MISSING.
    """
    results: dict[PartKey, PartStatus] = {}
    for nodeid, outcome in case_outcomes:
        key = parse_node_id(nodeid)
        if key is None:
            continue
        current = results.get(key, PartStatus.MISSING)
        if outcome == "failed" or current is PartStatus.FAIL:
            results[key] = PartStatus.FAIL
        elif outcome == "passed":
            results[key] = PartStatus.PASS
        else:
            results[key] = current
    return results


_OUTCOME_PRIORITY = {"passed": 0, "skipped": 1, "failed": 2}


class _OutcomeCollector:
    def __init__(self) -> None:
        self.outcomes: dict[str, str] = {}

    def _record(self, nodeid: str, outcome: str) -> None:
        previous = self.outcomes.get(nodeid)
        if previous is None or _OUTCOME_PRIORITY[outcome] > _OUTCOME_PRIORITY[previous]:
            self.outcomes[nodeid] = outcome

    def pytest_runtest_logreport(self, report: pytest.TestReport) -> None:
        if report.failed:
            self._record(report.nodeid, "failed")
        elif report.skipped or hasattr(report, "wasxfail"):
            self._record(report.nodeid, "skipped")
        elif report.when == "call":
            self._record(report.nodeid, "passed")

    def pytest_collectreport(self, report: pytest.CollectReport) -> None:
        if report.failed and "::" not in report.nodeid and parse_test_file(report.nodeid) is not None:
            for part in PARTS:
                self._record(f"{report.nodeid}::test_{part}", "failed")


def _run_part_tests() -> dict[PartKey, PartStatus]:
    tests_dir = os.path.abspath(os.path.join(ROOT_DIR, "../../tests"))
    collector = _OutcomeCollector()
    pytest.main(
        [tests_dir, "-q", "-p", "no:cacheprovider", "--continue-on-collection-errors", "-k", "test_part_one or test_part_two"],
        plugins=[collector],
    )
    return aggregate_outcomes(collector.outcomes.items())


def _find_completed_days(test_results: dict[PartKey, PartStatus]) -> YearDayType:
    items: YearDayType = {}

    for year_path in get_full_year_paths():
        year = clean_year(year_path)
        items[year] = {}

        for day_file in get_full_day_paths(year_path):
            day = clean_day(day_file)
            items[year][day] = {part: test_results.get((year, day, part), PartStatus.MISSING) for part in PARTS}

    return items


if __name__ == "__main__":
    generate_readme()
