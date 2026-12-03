#!/bin/bash

YEAR="2026"
DAY="${1:-1}"
DIR="day${DAY}"
OUT="${DIR}/input.txt"

if [[ -f "$OUT" ]]; then
    echo "Using cached $OUT"
    exit 0
fi

curl -fsSL \
    -H "Cookie: session=${AOC_SESSION_COOKIE}" \
    -H "User-Agent: github.com/dominic-burke/aoc by dominicjburke@protonmail.com" \
    "https://adventofcode.com/${YEAR}/day/${DAY}/input" \
    -o "$OUT"