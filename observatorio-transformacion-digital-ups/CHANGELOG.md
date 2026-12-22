# Changelog

## 3.2.0 - Notion vigente + trazabilidad OKR/KPI y cálculo automático

- Revisada la cartera Notion vigente con 29 iniciativas y actualizado el avance publicado al 2026-12-22.
- Corregida la precedencia del avance: un porcentaje Notion más reciente reemplaza verificaciones antiguas derivadas de actividades, sin pisar una verificación manual posterior.
- Las iniciativas nuevas y existentes pueden vincular KR/OKR y KPI.
- Los administradores pueden seleccionar KPI existentes o crear nuevos KPI con fórmula segura predefinida.
- Fórmulas soportadas: valor directo, porcentaje, razón, diferencia y reducción porcentual.
- Se almacenan mediciones KPI históricas, datos fuente, usuario, fecha y observación.
- Una nueva medición recalcula el KPI, su cumplimiento normalizado y los KR/OKR vinculados; IOC, IKO e IGTD reflejan el cambio en la siguiente consulta.
- Los KPI operativos creados/medidos desde la plataforma tienen precedencia analítica sobre KPI mock de demostración.
- Preparada la estructura de fuente de datos KPI para captura manual y futuras integraciones API/SQL.
- Plataforma identificada como versión 3.2.0.


## 3.1.1 - Revisión de mejoras adjuntas y contrato matemático

- Revisada la versión adjunta `ups-digital-observatory-v3.zip` frente a la rama vigente.
- Confirmado que las fórmulas C_d, M_d, IGMD, IOC, IKO, IGTD y sensibilidad no cambian.
- Integrados docstrings/comentarios útiles del motor, seed y agregación del modelo 16 sin alterar comportamiento.
- Añadida suite `test_model_regression.py` para bloquear regresiones del modelo formal UPS.
- No se incorporó formateo frontend sin impacto visual/funcional; se preservan API v1, SwaggerHub, forecasting y manual v3.1.
- Informe técnico: `docs/REVIEW_ATTACHED_V3.md`.

## 3.1.0 - API Governance, SwaggerHub & Forecast Baseline

- Contrato REST canonico versionado bajo `/api/v1` con compatibilidad legacy oculta del OpenAPI.
- Frontend migrado a `/backend/api/v1`.
- Seguridad de sesion declarada como esquema `APIKeyCookie` en OpenAPI.
- Diccionario ejecutable `GET /api/v1/catalog` y documentacion `docs/API_DICTIONARY.md`.
- Exportacion reproducible de `openapi/openapi.json`.
- Workflow GitHub Actions para crear/actualizar el contrato en SwaggerHub Catalog.
- ReDoc habilitado ademas de Swagger UI.
- Escenario determinista `GET /api/v1/forecast/schedule` para proyectar IGMD/IGTD si se cumple el cronograma registrado.
- Hoja de ruta de IA/LLM con arquitectura hibrida y requisitos de datos historicos.
- Correccion de actualizacion de fecha en cambio de contrasena.
- Suite backend ampliada a 15 pruebas.

## 2.0.0 — Portal público + gestión autorizada

- Nueva navegación pública: Inicio, Modelo TD, Dimensiones, Contacto y Acceso autorizado.
- Página principal con dashboard IGTD y madurez D1–D5.
- Página explicativa del modelo de tres capas y objetivos O1–O5.
- Página detallada de D1–D5.
- Contacto institucional `transformaciondigital@ups.edu.ec`.
- Autenticación local segura con sesiones HTTP-only, PBKDF2 y tokens almacenados como hash.
- Roles `admin` y `responsible` con permisos por iniciativa.
- Edición autorizada de actividades con justificación obligatoria.
- Historial auditable de cambios de avance/estado.
- Carga/descarga autorizada de archivos de evidencia.
- Volúmenes Docker persistentes para evidencias.
- Gestión administrativa de usuarios y permisos.
- Formulario de nuevas iniciativas basado en la plantilla Notion UPS y alineado a O1–O5 / D1–D5.
- Protección del endpoint histórico de verificación de avance.
- Suite backend ampliada a 11 tests.

## 1.1.0 — Docker environments

- Añadido entorno Mac con hot reload (`docker-compose.mac.yml`).
- Añadido entorno de pruebas reproducibles (`docker-compose.test.yml`).
- Endurecido despliegue de servidor con Nginx, healthchecks, red privada y rotación de logs.
- Dockerfiles multi-stage para API y Web.
- Contenedores de aplicación no root.
- Endpoint `/health/ready` con comprobación real de base de datos.
- Scripts `check-mac`, `test-mac`, `reset-mac` y Makefile.
- Documentación separada para Mac, testing y servidor.
