from adventofcode.year_2016.day_06_2016 import decodeMessage


def test_decodeMessage_one():
    assert (
        decodeMessage(
            [
                "eedadn",
                "drvtee",
                "eandsr",
                "raavrd",
                "atevrs",
                "tsrnev",
                "sdttsa",
                "rasrtv",
                "nssdts",
                "ntnada",
                "svetve",
                "tesnvt",
                "vntsnd",
                "vrdear",
                "dvrsen",
                "enarar",
            ]
        )
        == "easter"
    )


def test_decodeMessage_two():
    assert (
        decodeMessage(
            [
                "eedadn",
                "drvtee",
                "eandsr",
                "raavrd",
                "atevrs",
                "tsrnev",
                "sdttsa",
                "rasrtv",
                "nssdts",
                "ntnada",
                "svetve",
                "tesnvt",
                "vntsnd",
                "vrdear",
                "dvrsen",
                "enarar",
            ],
            True,
        )
        == "advent"
    )
