# Integración CAG en proyecto RAG existente

## Nombre del proyecto

Integración de CAG (Context-Augmented Generation) en sistema de recuperación de conocimiento tipo RAG.

## Descripción general

Este proyecto integra una capa de contexto persistente sobre un backend Python que ya contaba con recuperación de documentos RAG. El frontend es estático y consume un backend de preguntas y respuestas.

## Problema resuelto

Se agregó la capacidad de guardar y reutilizar contexto del usuario para enriquecer respuestas, manteniendo la recuperación documental original intacta.

## Objetivo de la integración CAG

El objetivo principal es complementar el flujo RAG existente con contexto persistente de usuario que pueda mejorar la relevancia de las respuestas sin reemplazar la lógica de búsqueda documental ya implementada.

## Arquitectura general

- `backend/`: servidor Python, lógica de preguntas y respuestas, persistencia de contexto y módulo CAG.
- `frontend/`: interfaz web estática para interacción con el backend.
- `data/`: base de conocimiento y almacenamiento local de datos.
- `tests/base/`: pruebas unitarias TDD para el módulo CAG.
- `docs/`: documentación técnica, BDD, TDD, Scrum y evidencias.

## Cómo CAG complementa a RAG

CAG se usa para recuperar contexto de usuario almacenado, rankearlo por coincidencia de palabras con la pregunta actual y combinarlo con los documentos recuperados por RAG. El backend sigue ejecutando la recuperación documental original y luego aplica el contexto CAG de forma incremental.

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

## Instalación y requisitos

No hay `package.json` ni `requirements.txt` en este proyecto. Se usa Python estándar y módulos de la biblioteca estándar.

### Requisitos

- Python 3.x
- No se requieren dependencias externas adicionales para la integración CAG básica.

## Ejecución del backend

Desde la raíz del repositorio:

```powershell
$env:PYTHONPATH="."; python -m backend.server
```

El backend se ejecuta en `http://127.0.0.1:8000`.

## Ejecución del frontend

Abra `frontend/index.html` en un navegador.

También se puede servir con un servidor estático local:

```powershell
cd frontend
python -m http.server 8000
```

## Ejecución de pruebas

Desde la raíz del repositorio:

```powershell
$env:PYTHONPATH="."; python -m unittest discover -s tests/base -p "test_*.py"
```

## BDD

Los escenarios de comportamiento esperado para CAG están documentados en:

- `docs/bdd/cag.feature`

## TDD

Las pruebas TDD iniciales para el módulo CAG están en:

- `tests/base/test_context_store.py`
- `tests/base/test_cag_logic.py`

## Scrum

La documentación Scrum se encuentra en:

- `docs/scrum/backlog.md`
- `docs/scrum/sprint-1.md`
- `docs/scrum/sprint-2.md`
- `docs/scrum/cierre.md`

## Uso documentado de IA

El uso cronológico de GitHub Copilot como asistente técnico está documentado en:

- `PROMPTS.md`

## Evidencias

Las evidencias de análisis, diseño, pruebas y validación están en:

- `docs/evidencias/`

## Documentación adicional

- Arquitectura técnica: `docs/arquitectura-cag.md`
- Escenarios BDD: `docs/bdd/cag.feature`
- Scrum: `docs/scrum/`
- Plan de pruebas TDD: `docs/tdd/plan-tdd.md`
- Entrega final: `docs/entrega-final.md`
- Explicación técnica para defensa: `docs/explicacion-tecnica.md`

## Limitaciones técnicas

- No se utiliza un modelo LLM real en esta fase; el prompt enriquecido se construye internamente.
- El ranking de contexto es básico y se basa en coincidencia de palabras.
- La persistencia actual usa SQLite local, adecuada para prototipos y pruebas, pero no dimensionada para alta concurrencia.

## Explicación técnica breve para defensa

Esta integración mantiene la recuperación RAG existente y añade una capa CAG que guarda contexto del usuario, lo recupera de forma persistente y lo utiliza para enriquecer la respuesta. La solución es incremental, verificable con BDD y TDD, y está documentada con evidencias que respaldan la validación del proceso.
