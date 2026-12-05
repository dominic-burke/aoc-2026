#!/bin/bash

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
YEAR="2026"
DAY="${1:-1}"
DIR="day${DAY}"
OUT="${DIR}/input"

if [[ -f "$OUT" ]]; then
    echo "Using cached $OUT"
    exit 0
fi

mkdir -p "$DIR"

touch ${DIR}/day${DAY}.py
touch ${DIR}/sample

curl -fsSL \
    -H "Cookie: session=${AOC_SESSION_COOKIE}" \
    -H "User-Agent: github.com/dominic-burke/aoc by dominicjburke@protonmail.com" \
    "https://adventofcode.com/${YEAR}/day/${DAY}/input" \
    -o "$OUT"