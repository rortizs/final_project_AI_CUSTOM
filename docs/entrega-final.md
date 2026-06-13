# Entrega final

## Checklist de entregables

- [x] Módulo CAG integrado al flujo RAG existente.
- [x] Persistencia de contexto de usuario con SQLite.
- [x] Pruebas TDD en `tests/base`.
- [x] Escenarios BDD en `docs/bdd/cag.feature`.
- [x] Documentación Scrum en `docs/scrum/`.
- [x] Documentación técnica en `docs/arquitectura-cag.md`.
- [x] Uso de IA documentado en `PROMPTS.md`.
- [x] Evidencias registradas en `docs/evidencias/`.
- [x] Rama de trabajo usada: `feature/cag-integration`.

## URL pública del fork

- PENDIENTE: agregar URL pública del fork

## Rama de trabajo usada

- `feature/cag-integration`

## Instrucciones para ejecutar pruebas

Desde la raíz del repositorio:

```powershell
$env:PYTHONPATH="."; python -m unittest discover -s tests/base -p "test_*.py"
```

## Instrucciones para ejecutar backend

Desde la raíz del repositorio:

```powershell
$env:PYTHONPATH="."; python -m backend.server
```

## Instrucciones para abrir frontend

Abra `frontend/index.html` en un navegador.

O bien, sirva la carpeta con un servidor estático local:

```powershell
cd frontend
python -m http.server 8000
```

## Archivos principales creados o modificados

- `backend/context_store_sqlite.py`
- `backend/cag_service.py`
- `backend/store.py`
- `backend/assistant.py`
- `backend/server.py`
- `docs/arquitectura-cag.md`
- `docs/bdd/cag.feature`
- `docs/scrum/backlog.md`
- `docs/scrum/sprint-1.md`
- `docs/scrum/sprint-2.md`
- `docs/scrum/cierre.md`
- `tests/base/test_context_store.py`
- `tests/base/test_cag_logic.py`
- `PROMPTS.md`
- `docs/entrega-final.md`
- `docs/explicacion-tecnica.md`

## Evidencias disponibles

- Toda evidencia de análisis, diseño y pruebas se encuentra en `docs/evidencias/`.

## Indicaciones para Pull Request y merge

- Crear Pull Request desde `feature/cag-integration` hacia `main`.
- Incluir en la descripción el alcance: integración CAG complementaria a RAG, persistencia SQLite, pruebas TDD, BDD y documentación completa.
- Adjuntar capturas de los resultados de pruebas y cualquier verificación manual clave.
- PENDIENTE: agregar captura del Pull Request.
- PENDIENTE: agregar captura del merge a `main`.
