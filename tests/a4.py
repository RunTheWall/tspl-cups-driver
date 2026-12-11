"""Hardware-free regression test for the 4B-2081PA raster profile."""

import os
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]
PPD = ROOT / "ppd/4B-2081PA.ppd"
BITMAP = re.compile(rb"BITMAP 0,0,(\d+),(\d+),1,")
PRINT = re.compile(rb"\r\nPRINT 1,(\d+)\r\n")


def parse_pages(stream):
    """Read TSPL commands around the bitmap, using its dimensions for framing."""
    offset = 0
    while offset < len(stream):
        header = BITMAP.search(stream, offset)
        assert header, "Missing BITMAP header"
        commands = stream[offset:header.start()].strip().split(b"\r\n")
        row_bytes, height = map(int, header.groups())
        end = header.end() + row_bytes * height
        suffix = PRINT.match(stream, end)
        assert suffix, "Missing PRINT immediately after bitmap payload"
        yield commands, row_bytes, height, stream[header.end():end], int(suffix[1])
        offset = suffix.end()


def test():
    subprocess.run(["make", "-s", "src/rastertotspl", "tests/mkras"],
                   cwd=ROOT, check=True)
    env = dict(os.environ, PPD=str(PPD))
    argv = [ROOT / "src/rastertotspl", "1", "tester", "a4", "3", ""]

    def raster(width, dpi):
        return subprocess.check_output([ROOT / "tests/mkras", str(width), str(dpi)])

    def convert(data, ppd_env=env, output=subprocess.PIPE):
        return subprocess.run(argv, input=data, env=ppd_env, stdout=output,
                              stderr=subprocess.PIPE)

    data = raster(1678, 203)
    result = convert(data)
    assert result.returncode == 0, result.stderr
    assert b"clipping" not in result.stderr, result.stderr
    pages = list(parse_pages(result.stdout))
    assert len(pages) == 2, len(pages)
    expected_commands = [
        b"SIZE 210 mm,297 mm", b"GAP 0 mm,0 mm", b"DENSITY 8",
        b"DIRECTION 0,0", b"REFERENCE 0,0", b"CLS",
    ]
    white = b"\xff" * 210
    left = b"\x7f" + white[1:]
    right = white[:-1] + b"\xfb"  # dot 1677, followed by two white padding bits
    for (commands, row_bytes, height, bitmap, copies), top, bottom, expected_copies in (
        (pages[0], left, right, 1),
        (pages[1], right, left, 4),
    ):
        assert commands == expected_commands, commands
        assert (row_bytes, height, copies) == (210, 2374, expected_copies)
        assert bitmap == top + white * (height - 2) + bottom

    with_empty_page = subprocess.check_output(
        [ROOT / "tests/mkras", "1678", "203", "--trailing-empty-page"])
    for ppd_env in (env, dict(env, PPD=str(ROOT / "ppd/tspl-label.ppd"))):
        baseline = convert(data, ppd_env)
        skipped = convert(with_empty_page, ppd_env)
        assert skipped.returncode == 0, skipped.stderr
        assert list(parse_pages(skipped.stdout)) == list(parse_pages(baseline.stdout))[:1]

    narrow = convert(data, dict(env, PPD=str(ROOT / "ppd/tspl-label.ppd")))
    assert narrow.returncode == 0 and b"clipping the right edge" in narrow.stderr
    assert [page[1] for page in parse_pages(narrow.stdout)] == [102, 102]

    for bad_data, error in (
        (raster(1681, 203), b"wider than profile limit"),
        (raster(1678, 300), b"requires 203 dpi"),
        (b"not a raster", b"cannot read CUPS raster"),
        (data[:len(data) // 2 - 1], b"raster truncated"),
    ):
        result = convert(bad_data)
        assert result.returncode != 0 and error in result.stderr, result.stderr
        assert not result.stdout

    truncated = convert(data[:-1])
    assert truncated.returncode != 0 and b"raster truncated" in truncated.stderr
    assert list(parse_pages(truncated.stdout)) == pages[:1]

    with open(os.devnull, "rb") as output:
        failure = convert(data, output=output)
    assert failure.returncode != 0 and b"writing TSPL output" in failure.stderr

    print("A4 profile test OK")


if __name__ == "__main__":
    test()
