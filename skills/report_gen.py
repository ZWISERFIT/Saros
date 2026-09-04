"""Saros 技能模块 — 报告生成。

依据：167号呈批件 Phase 1 骨架。
scope: report-generation
"""

import time


def generate_daily_report(store_id: str, date: str = None) -> dict:
    """生成日报。"""
    if date is None:
        date = time.strftime("%Y-%m-%d")
    return {
        "status": "skeleton",
        "report_type": "daily",
        "store_id": store_id,
        "date": date,
        "message": "Phase 1 骨架，无真实运营数据",
    }


def generate_weekly_report(store_id: str, week: str = None) -> dict:
    """生成周报。"""
    return {
        "status": "skeleton",
        "report_type": "weekly",
        "store_id": store_id,
        "week": week,
        "message": "Phase 1 骨架，无真实运营数据",
    }
