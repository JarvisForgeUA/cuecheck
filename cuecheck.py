"""Check UTF-8 SubRip captions locally."""
import argparse
import json
import re
import sys
from pathlib import Path

STAMP = r"(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})"
TIMING = re.compile(STAMP + r"\s*-->\s*" + STAMP, re.ASCII)


def millis(parts):
    h, m, s, ms = map(int, parts)
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def check(text):
    issues = []
    end_max = 0
    previous = -1
    lines = text.lstrip("\ufeff").splitlines()
    i = 0
    count = 0
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue
        first = i
        while i < len(lines) and lines[i].strip():
            i += 1
        block = lines[first:i]
        count += 1

        def report(code, offset=0):
            issues.append(dict(line=first + offset + 1, code=code))

        if not block[0].strip().isascii() or not block[0].strip().isdigit():
            report("missing_index")
            continue
        if block[0].strip() != str(count):
            report("index_sequence")
        match = TIMING.fullmatch(block[1].strip()) if len(block) > 1 else None
        if not match:
            report("invalid_time", min(1, len(block)-1))
            continue
        if len(block) == 2:
            report("empty_caption", 1)
        for offset, line in enumerate(block[2:], 2):
            if TIMING.fullmatch(line.strip()):
                report("missing_separator", offset)
        start, end = millis(match.groups()[:4]), millis(match.groups()[4:])
        if end <= start:
            report("invalid_duration", 1)
            continue
        if start < previous:
            report("out_of_order", 1)
        elif start < end_max:
            report("overlap", 1)
        previous = start
        end_max = max(end_max, end)
    return issues if count else [dict(line=1, code="empty_file")]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    results = []
    status = 0
    for path in args.files:
        try:
            findings = check(path.read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeError) as error:
            findings = [dict(line=None, code=type(error).__name__)]
            status = 2
        results.append(dict(file=str(path), issues=findings))
        if findings:
            status = max(status, 1)
    if args.json:
        print(json.dumps(results, ensure_ascii=False))
    else:
        for result in results:
            for issue in result["issues"]:
                print(f"{result['file']}:{issue['line'] or '-'} {issue['code']}")
            if not result["issues"]:
                print(result["file"], "OK")
    return status


if __name__ == "__main__":
    sys.exit(main())
