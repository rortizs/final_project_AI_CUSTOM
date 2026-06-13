# Sprint 2

## Periodo

- Inicio: 2026-06-12
- Fin estimado: 2026-06-12

## Objetivos

- Implementar la integración de CAG en el backend existente.
- Integrar persistencia de contexto y ranking simple de contexto.
- Validar la solución con pruebas unitarias y pruebas manuales.

## Tareas

- Crear `backend/context_store_sqlite.py` y `backend/cag_service.py`.
- Implementar almacenamiento de contexto persistente con SQLite.
- Añadir lógica de ranking por coincidencia de palabras y construcción de prompt.
- Conectar la capa CAG con el flujo de respuestas en `backend/assistant.py`.
- Ajustar `backend/server.py` para manejar correctamente JSON y context saving.
- Registrar evidencias en `docs/evidencias` y actualizar `PROMPTS.md`.

## Criterios de aceptación

- El módulo CAG se integra sin eliminar la lógica RAG existente.
- El backend sigue devolviendo el formato de respuesta anterior con la opción de `context_used`.
- Las pruebas unitarias TDD para CAG pasan en `tests/base`.
- El endpoint `/api/context` almacena y recupera contexto persistente.
