"""Check university timetable CSV exports for room and block-section collisions."""

import csv
from collections import defaultdict
from pathlib import Path
import sys


def parse_minutes(hhmm: str) -> int:
    h, m = hhmm.strip().split(":")
    return int(h) * 60 + int(m)


def expand_days(raw: str) -> list[str]:
    text = raw.strip()
    upper = text.upper()
    full_days = {
        "MONDAY": "Monday", "TUESDAY": "Tuesday", "WEDNESDAY": "Wednesday",
        "THURSDAY": "Thursday", "FRIDAY": "Friday", "SATURDAY": "Saturday", "SUNDAY": "Sunday",
    }
    if upper in full_days:
        return [full_days[upper]]
    mapping = {"M": "Monday", "W": "Wednesday", "F": "Friday", "S": "Saturday", "T": "Tuesday"}
    days = []
    i = 0
    while i < len(upper):
        if upper[i:i + 2] == "TH":
            days.append("Thursday")
            i += 2
        elif upper[i] in mapping:
            days.append(mapping[upper[i]])
            i += 1
        elif upper[i] in ("/", ",", "-", " "):
            i += 1
        else:
            days.append(text[i:])
            break
    return days or [text]


def check_csv(csv_path: Path) -> tuple[int, int, int]:
    with csv_path.open(encoding="utf-8", errors="replace", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return 0, 0, 0

    room_slots: dict[tuple[str, str], list[tuple[int, int, str]]] = defaultdict(list)
    block_slots: dict[tuple[str, str], list[tuple[int, int, str]]] = defaultdict(list)

    for row in rows:
        room = (row.get("Room") or "").strip()
        block = (row.get("Program-Year-Block") or "").strip()
        label = (row.get("Component") or row.get("Course Code") or row.get("Course") or "").strip()
        if "Start" in row and "End" in row:
            start = parse_minutes(row["Start"])
            end = parse_minutes(row["End"])
            days = expand_days(row.get("Day", ""))
        elif "Time" in row and "-" in (row.get("Time") or ""):
            t0, t1 = row["Time"].split("-", 1)
            start = parse_minutes(t0)
            end = parse_minutes(t1)
            days = expand_days(row.get("Days", ""))
        else:
            continue

        for day in days:
            if room:
                room_slots[(room, day)].append((start, end, label))
            if block:
                block_slots[(block, day)].append((start, end, label))

    def count_overlaps(buckets) -> int:
        overlaps = 0
        for entries in buckets.values():
            entries.sort()
            for i in range(1, len(entries)):
                if entries[i][0] < entries[i - 1][1]:
                    overlaps += 1
        return overlaps

    return len(rows), count_overlaps(room_slots), count_overlaps(block_slots)


def main() -> int:
    targets = [Path(p) for p in sys.argv[1:]] or sorted(Path("results").glob("*/1st_Sem_Schedule/_schedule_ALL.csv"))
    if not targets:
        print("No schedule CSV files found.")
        return 1
    failed = False
    for path in targets:
        total, room_clashes, block_clashes = check_csv(path)
        status = "PASS" if (room_clashes == 0 and block_clashes == 0) else "FAIL"
        if status == "FAIL":
            failed = True
        label = path.parts[-3] if len(path.parts) >= 3 else str(path)
        print(f"[{status}] {label}: {total} rows | room overlaps={room_clashes} | block overlaps={block_clashes}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
