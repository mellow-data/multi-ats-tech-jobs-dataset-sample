"""Typed Python dataclass and CSV/Parquet loader for Multi-ATS Tech Jobs Feed (Greenhouse, Lever & Ashby) Sample Dataset."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Any, List, Optional


@dataclass
class ApifyAtsJobsRecord:
    ats_platform: Optional[Any] = None
    company_slug: Optional[Any] = None
    company_name: Optional[Any] = None
    title: Optional[Any] = None
    department_norm: Optional[Any] = None
    seniority: Optional[Any] = None
    employment_type: Optional[Any] = None
    location: Optional[Any] = None
    country_hint: Optional[Any] = None
    work_mode: Optional[Any] = None
    is_remote: Optional[Any] = None
    has_salary: Optional[Any] = None
    salary_min_usd: Optional[Any] = None
    salary_max_usd: Optional[Any] = None
    salary_currency: Optional[Any] = None
    skills_json: Optional[Any] = None
    job_url: Optional[Any] = None
    published_at: Optional[Any] = None


def load_sample_csv(path: Path = Path('data/sample.csv')) -> List[ApifyAtsJobsRecord]:
    with path.open('r', encoding='utf-8', newline='') as f:
        return [ApifyAtsJobsRecord(**row) for row in csv.DictReader(f)]
