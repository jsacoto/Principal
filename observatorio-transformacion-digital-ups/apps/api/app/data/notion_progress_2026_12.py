from __future__ import annotations

# Snapshot auditable de los porcentajes publicados en la cartera Notion UPS.
# Fuente revisada: Cartera - Iniciativas de Transformación Digital
# https://app.notion.com/p/175b0841d99482f0a2a881a9c73be108
# Fecha de revisión: 2026-12-22
SNAPSHOT_DATE = "2026-12-22T17:28:00"

NOTION_PROGRESS = {
    "1.a": 89.19,
    "1.b": 47.00,
    "2": 88.75,
    "3.a": 100.00,
    "3.b": 38.92,
    "4": 96.00,
    "5": 100.00,
    "6": 66.67,
    "7": 65.56,
    "8.a": 70.00,
    "8.b": 100.00,
    "9": 81.88,
    "10": 72.78,
    "11": 66.67,
    "12": 91.43,
    "13": 100.00,
    "14": 46.67,
    "15": 0.00,
    "16": 10.00,
    "17": 1.43,
    "18": 9.57,
    "19": 70.00,
    "20": 6.25,
    "21": 38.00,
    "22": 49.23,
    "23": 15.00,
    "24": 100.00,
    "25": 71.25,
    "26": 99.55,
}


def apply_snapshot(db) -> int:
    """Actualiza el avance reportado desde Notion sin pisar una verificación manual posterior."""
    from datetime import datetime
    from sqlalchemy import select
    from ..models import Initiative

    snapshot_at = datetime.fromisoformat(SNAPSHOT_DATE)
    updated = 0
    for code, progress in NOTION_PROGRESS.items():
        initiative = db.scalar(select(Initiative).where(Initiative.code == code))
        if not initiative:
            continue
        if initiative.data_origin != "notion_snapshot":
            continue
        if initiative.progress_verified_at and initiative.progress_verified_at > snapshot_at:
            continue
        initiative.reported_progress = float(progress)
        # Una verificación derivada del snapshot/actividades anterior no debe prevalecer
        # sobre una actualización Notion más reciente.
        if not initiative.progress_verified_at or initiative.progress_verified_at <= snapshot_at:
            initiative.verified_progress = None
            initiative.progress_verified_by = None
            initiative.progress_verification_note = ""
        initiative.last_synced_at = snapshot_at
        db.add(initiative)
        updated += 1
    if updated:
        db.commit()
    return updated
