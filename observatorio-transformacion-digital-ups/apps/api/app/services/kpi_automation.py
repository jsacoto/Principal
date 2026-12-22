from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from ..engine import normalize_kpi
from ..models import KPI, KPIFormula, KPIMeasurement, KeyResult, TraceabilityRecord


FORMULA_LABELS = {
    "direct": "valor",
    "percentage": "(numerador / denominador) * 100",
    "ratio": "numerador / denominador",
    "difference": "valor_final - valor_inicial",
    "reduction_percentage": "((linea_base - valor_actual) / linea_base) * 100",
}


def utcnow_naive() -> datetime:
    return datetime.now(UTC).replace(tzinfo=None)


def calculate_formula(formula_type: str, inputs: dict[str, float]) -> float:
    if formula_type == "direct":
        return float(inputs["value"])
    if formula_type == "percentage":
        denominator = float(inputs["denominator"])
        if denominator == 0:
            raise ValueError("El denominador del KPI no puede ser cero")
        return 100.0 * float(inputs["numerator"]) / denominator
    if formula_type == "ratio":
        denominator = float(inputs["denominator"])
        if denominator == 0:
            raise ValueError("El denominador del KPI no puede ser cero")
        return float(inputs["numerator"]) / denominator
    if formula_type == "difference":
        return float(inputs["final_value"]) - float(inputs["initial_value"])
    if formula_type == "reduction_percentage":
        baseline = float(inputs["baseline"])
        if baseline == 0:
            raise ValueError("La línea base del KPI no puede ser cero")
        return 100.0 * (baseline - float(inputs["current_value"])) / baseline
    raise ValueError(f"Tipo de fórmula no soportado: {formula_type}")


def formula_inputs(formula_type: str) -> list[str]:
    return {
        "direct": ["value"],
        "percentage": ["numerator", "denominator"],
        "ratio": ["numerator", "denominator"],
        "difference": ["initial_value", "final_value"],
        "reduction_percentage": ["baseline", "current_value"],
    }.get(formula_type, [])


def linked_kpi_codes_by_kr(db: Session) -> dict[str, list[tuple[str, float | None]]]:
    rows = db.scalars(
        select(TraceabilityRecord).where(
            TraceabilityRecord.from_type == "key_result",
            TraceabilityRecord.to_type == "kpi",
            TraceabilityRecord.relation == "operationalized_by",
            TraceabilityRecord.source.in_(["platform_template", "platform_management"]),
        )
    ).all()
    result: dict[str, list[tuple[str, float | None]]] = {}
    for row in rows:
        result.setdefault(row.from_key, []).append((row.to_key, row.weight))
    return result


def derive_kr_compliance_from_kpis(
    db: Session,
    normalized_by_kpi: dict[str, float],
) -> dict[str, float]:
    links = linked_kpi_codes_by_kr(db)
    result: dict[str, float] = {}
    for kr_code, kpi_links in links.items():
        available = [(code, weight) for code, weight in kpi_links if code in normalized_by_kpi]
        if not available:
            continue
        raw_weights = [
            float(weight) if weight is not None and float(weight) > 0 else 1.0
            for _, weight in available
        ]
        total = sum(raw_weights)
        result[kr_code] = sum(
            normalized_by_kpi[code] * weight
            for (code, _), weight in zip(available, raw_weights)
        ) / total
    return result


def upsert_formula(
    db: Session,
    kpi: KPI,
    formula_type: str,
    expression: str | None,
    input_schema: dict[str, Any] | None,
    user_id: int | None,
) -> KPIFormula:
    row = db.scalar(select(KPIFormula).where(KPIFormula.kpi_id == kpi.id))
    if row is None:
        row = KPIFormula(kpi_id=kpi.id)
    row.formula_type = formula_type
    row.expression = (expression or FORMULA_LABELS.get(formula_type, formula_type)).strip()
    row.input_schema = input_schema or {"required": formula_inputs(formula_type)}
    row.created_by_user_id = row.created_by_user_id or user_id
    row.updated_at = utcnow_naive()
    db.add(row)
    return row


def record_measurement(
    db: Session,
    *,
    kpi: KPI,
    initiative_id: int | None,
    inputs: dict[str, float],
    note: str,
    user_id: int,
) -> KPIMeasurement:
    formula = db.scalar(select(KPIFormula).where(KPIFormula.kpi_id == kpi.id))
    formula_type = formula.formula_type if formula else "direct"
    value = calculate_formula(formula_type, inputs)
    normalized = normalize_kpi(value, kpi.target_value, kpi.direction)
    kpi.current_value = value
    db.add(kpi)
    measurement = KPIMeasurement(
        kpi_id=kpi.id,
        initiative_id=initiative_id,
        measured_value=value,
        normalized_value=normalized,
        inputs=inputs,
        note=note.strip(),
        created_by_user_id=user_id,
    )
    db.add(measurement)
    return measurement
