#!/usr/bin/env python3
"""Free, read-only CSV-to-JSON single-field ID preservation check."""
import argparse
import csv
import io
import json
import os
import stat
import sys
from pathlib import Path

VERSION = "1.0.0"
MAX_BYTES = 128 * 1024
MAX_ROWS = 200
MAX_COLS = 40
MAX_ID = 128

class InputError(ValueError):
    pass

def fail(code):
    raise InputError(code)

def decode_input(raw):
    if len(raw) > MAX_BYTES:
        fail("INPUT_TOO_LARGE")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        fail("INVALID_UTF8")
    if "\x00" in text:
        fail("NUL_CHARACTER")
    return text

def read_bounded(path):
    try:
        target = Path(path)
        if not target.is_file():
            fail("NOT_REGULAR_FILE")
        fd = os.open(target, os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0))
        with os.fdopen(fd, "rb") as f:
            if not stat.S_ISREG(os.fstat(f.fileno()).st_mode):
                fail("NOT_REGULAR_FILE")
            raw = f.read(MAX_BYTES + 1)
    except OSError:
        fail("FILE_READ_ERROR")
    return raw

def strict_object(pairs):
    o = {}
    for k, v in pairs:
        if k in o:
            fail("DUPLICATE_JSON_KEY")
        o[k] = v
    return o

def read_csv_ids(raw, column):
    try:
        r = csv.reader(io.StringIO(decode_input(raw), newline=""), strict=True)
        header = next(r, None)
        if not header or len(header) > MAX_COLS or not all(header) or len(set(header)) != len(header):
            fail("INVALID_CSV_HEADER")
        if column not in header:
            fail("CSV_COLUMN_MISSING")
        idx = header.index(column)
        ids = []
        for row in r:
            if len(ids) >= MAX_ROWS:
                fail("TOO_MANY_ROWS")
            if len(row) != len(header):
                fail("CSV_ROW_WIDTH")
            ids.append(row[idx])
        if not ids:
            fail("NO_CSV_ROWS")
        return ids
    except csv.Error:
        fail("INVALID_CSV")

def read_json_ids(raw, field):
    try:
        data = json.loads(decode_input(raw), object_pairs_hook=strict_object,
                          parse_constant=lambda _: fail("NONFINITE_JSON_NUMBER"))
    except (json.JSONDecodeError, RecursionError):
        fail("INVALID_JSON")
    except ValueError as err:
        if isinstance(err, InputError):
            raise
        fail("INVALID_JSON")
    if not isinstance(data, list):
        fail("JSON_NOT_ARRAY")
    if len(data) > MAX_ROWS:
        fail("TOO_MANY_ROWS")
    for row in data:
        if not isinstance(row, dict):
            fail("JSON_ROW_NOT_OBJECT")
    return [(field in row, row.get(field)) for row in data]

def check(csv_raw, json_raw, csv_column, json_field):
    if (not isinstance(csv_column, str) or not isinstance(json_field, str)
            or not 1 <= len(csv_column) <= MAX_ID or not 1 <= len(json_field) <= MAX_ID):
        fail("INVALID_FIELD_NAME")
    source = read_csv_ids(csv_raw, csv_column)
    target = read_json_ids(json_raw, json_field)
    issues = []
    def add(code, side, row=None):
        item = {"code": code, "side": side}
        if row is not None:
            item["row"] = row
        issues.append(item)
    if len(source) != len(target):
        add("ROW_COUNT_MISMATCH", "both")
    seen_src, seen_dst = set(), set()
    for i, value in enumerate(source, 1):
        if not value.strip() or len(value) > MAX_ID:
            add("CSV_ID_EMPTY_OR_TOO_LONG", "csv", i)
        if value in seen_src:
            add("DUPLICATE_ID", "csv", i)
        seen_src.add(value)
    for i, (present, value) in enumerate(target, 1):
        if not present:
            add("JSON_ID_MISSING", "json", i)
            continue
        if not isinstance(value, str):
            add("JSON_ID_NOT_STRING", "json", i)
            continue
        if not value.strip() or len(value) > MAX_ID:
            add("JSON_ID_EMPTY_OR_TOO_LONG", "json", i)
        if value in seen_dst:
            add("DUPLICATE_ID", "json", i)
        seen_dst.add(value)
        if i <= len(source) and source[i-1] != value:
            add("ID_CHANGED_OR_REORDERED", "both", i)
    return {"version": VERSION, "status": "REVIEW" if issues else "MATCH",
            "csv_rows": len(source), "json_rows": len(target),
            "issues": issues, "approval_granted": False}

SAMPLE_CSV = "商品ID,個数\n0001,2\n0002,3\n".encode("utf-8")
SAMPLE_JSON = b'[{"item_id":"0001","quantity":2},{"item_id":"0002","quantity":3}]'
SAMPLE_BAD_JSON = b'[{"item_id":1,"quantity":2},{"item_id":"0003","quantity":3}]'

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--csv")
    p.add_argument("--json")
    p.add_argument("--csv-column")
    p.add_argument("--json-field")
    p.add_argument("--demo", choices=("match", "review"),
                   help="Use only built-in fictional samples, no local files")
    args = p.parse_args(argv)
    try:
        if args.demo:
            if any(v is not None for v in (args.csv, args.json, args.csv_column, args.json_field)):
                fail("CONFLICTING_ARGUMENTS")
            result = check(SAMPLE_CSV, SAMPLE_JSON if args.demo == "match" else SAMPLE_BAD_JSON,
                           "商品ID", "item_id")
        else:
            if any(v is None for v in (args.csv, args.json, args.csv_column, args.json_field)):
                fail("MISSING_ARGUMENT")
            result = check(read_bounded(args.csv), read_bounded(args.json),
                           args.csv_column, args.json_field)
    except InputError as e:
        result = {"version": VERSION, "status": "INVALID_INPUT", "error": str(e),
                  "approval_granted": False}
    print(json.dumps(result, ensure_ascii=True, separators=(",", ":")))
    return {"MATCH": 0, "REVIEW": 1, "INVALID_INPUT": 2}[result["status"]]

if __name__ == "__main__":
    sys.exit(main())
