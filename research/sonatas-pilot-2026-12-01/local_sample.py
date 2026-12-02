"""Pilot: the local export search for the sampled sonatas still without a lead.

    uv run python tools/leads.py sonatas-pilot
    uv run python research/sonatas-pilot-2026-12-01/local_sample.py
    uv run python tools/leads.py sonatas-pilot   # picks up runs/sonatas-pilot/local.json
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
os.chdir(ROOT)
import local_search  # noqa: E402

local_search.GENRES = ("sonatas-pilot",)
local_search.main()
