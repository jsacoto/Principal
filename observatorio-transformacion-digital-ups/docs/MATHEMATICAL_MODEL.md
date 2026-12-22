# Motor matemático

## Capa 1 — Madurez Estructural

`C_d = Σ(E_i · I_i,d) / Σ(I_i,d)`

`M_d = 5 · C_d`

`IGMD = Σ(v_d · M_d)` con `Σv_d = 1`.

Niveles: Inicial ≤1.0; Emergente >1.0–2.5; En desarrollo >2.5–3.5; Avanzado >3.5–4.5; Transformador >4.5–5.0.

## Capa 2 — Cumplimiento Estratégico

Crecimiento/logro: `c_kr = min(1, x/m)`.

Reducción expresada como reducción lograda: `c_kr = min(1, r/r*)`.

El motor soporta también `lower_is_better = min(1, target/current)` cuando el KR se almacena como nivel bruto a reducir.

`O_o = Σ(w_kr · c_kr)` y `IOC = Σ(α_o · O_o)`; `IOC(5)=5·IOC`.

## Capa 3 — Desempeño Operativo

Mayor es mejor: `n_k = min(1, x/m)`.

Menor es mejor: `n_k = min(1, m/x)`.

`IKO = Σ(β_k · n_k)`; `IKO(5)=5·IKO`.

## Índice Global

`IGTD = λ1·IGMD + λ2·IOC(5) + λ3·IKO(5)`

Configuración estándar: `λ=(0.50, 0.30, 0.20)`.

## Sensibilidad

`ΔM_d / ΔE_i = 5·I_i,d / ΣI_i,d`.

La priorización selecciona iniciativas con contribución 2 o 3 en dimensiones bajo 3.0 y KRs bajo 0.60.

Implementación: `apps/api/app/engine.py`.


## Automatización KPI → KR/OKR → IGTD

Los usuarios no ingresan manualmente el porcentaje de cumplimiento del KPI cuando existe una fórmula. Registran sus datos fuente y el servidor calcula el valor observado.

Fórmulas controladas disponibles:

- Directo: `KPI = value`.
- Porcentaje: `KPI = 100 · numerator / denominator`.
- Razón: `KPI = numerator / denominator`.
- Diferencia: `KPI = final_value - initial_value`.
- Reducción porcentual: `KPI = 100 · (baseline - current_value) / baseline`.

Después se aplica la normalización institucional:

- Mayor es mejor: `n_k = min(1, KPI/meta)`.
- Menor es mejor: `n_k = min(1, meta/KPI)`.

Cuando un KR tiene KPI operativos explícitamente vinculados, su cumplimiento se deriva de la media ponderada de esos KPI normalizados. Los KR sin KPI operativo vinculado conservan su método de cálculo actual.

El flujo de recalculo es:

`datos fuente → KPI → KPI normalizado → KR/OKR → IOC/IKO → IGTD`.

Las expresiones no se ejecutan con `eval`: se usa un catálogo de fórmulas permitido para mantener seguridad, reproducibilidad y auditoría.
