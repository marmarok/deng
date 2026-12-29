#!/usr/bin/env python3
"""Rebuilds the two result tables from the per-clip error counts in this folder.  python3 check.py"""
import collections, csv, os
H = os.path.dirname(os.path.abspath(__file__)); T = collections.defaultdict(lambda: [0, 0, 0, 0, 0])
for r in csv.DictReader(open(f"{H}/ears-per-clip.csv")):
    t = T[r["set"], r["model"]]; t[0] += 1
    for k, c in enumerate(("word_errors", "words", "letter_errors", "letters"), 1): t[k] += int(r[c])
for (s, m), t in sorted(T.items(), key=lambda x: (x[0][0], x[1][1] / x[1][2])): print(f"{s:7s} {m:38s} clips {t[0]}  WER {100*t[1]/t[2]:5.1f}  CER {100*t[3]/t[4]:5.1f}")
V = collections.defaultdict(lambda: [0, 0, 0])
for r in csv.DictReader(open(f"{H}/voices-per-sentence.csv")): v = V[r["voice"]]; v[0] += 1; v[1] += int(r["letter_errors"]); v[2] += int(r["letters"])
for n, v in sorted(V.items(), key=lambda x: x[1][1] / x[1][2]): print(f"voice   {n:45s} sentences {v[0]}  CER {100*v[1]/v[2]:5.1f}")
