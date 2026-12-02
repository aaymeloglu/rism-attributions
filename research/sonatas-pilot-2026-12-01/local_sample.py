"""The local export search for one genre only (here the sonatas sample). tools/local_search.py now runs
every genre with a run in data/genres.json, sonatas included, so this is only needed to redo one.

    uv run python research/sonatas-pilot-2026-12-01/local_sample.py
    uv run python tools/leads.py sonatas   # picks up runs/sonatas/local.json
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
os.chdir(ROOT)
import local_search  # noqa: E402

local_search.GENRES = ("sonatas",)
local_search.main()
