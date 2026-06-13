# Arquitectura propuesta: Integración CAG (Context-Augmented Generation)

Fecha: 2026-06-12

Resumen
-------
Documento de diseño técnico para la integración incremental de CAG en el proyecto. CAG complementará el flujo RAG existente sin reemplazarlo. Este documento especifica responsabilidades, flujo, artefactos, pruebas y riesgos a mitigar antes de implementar.

1) Objetivo del módulo CAG
--------------------------
- Proveer una capa que gestione y aplique contexto de usuario persistente para enriquecer las consultas al generador (LLM), mejorando la coherencia y personalización de las respuestas.

2) Responsabilidades principales
-------------------------------
- Persistir contextos/fragmentos relevantes del usuario.
- Recuperar y rankear contextos relevantes para una pregunta dada.
- Construir el prompt enriquecido que combine contexto de usuario + documentos recuperados por RAG + pregunta.
- Invocar (vía abstracción) al cliente LLM para obtener la respuesta final.
- Exponer lógica testeable y desacoplada del I/O y del servidor HTTP.

3) Flujo general
----------------
Usuario → Backend HTTP (`/api/ask` / `/api/context`) → CAG service (rank + build prompt) → RAG (document retrieval) → Prompt enriquecido (contexto usuario + documentos + pregunta) → LLM (vía `llm_client`) → Post-procesado → Respuesta al usuario

4) Archivos nuevos propuestos
-----------------------------
- `backend/llm_client.py` — cliente/abstracción LLM (interfaz `generate(system, prompt)`); implementaciones stubeables para tests.
- `backend/cag_service.py` — lógica central de CAG: ranking, combinación y construcción de prompts.
- `backend/context_store_sqlite.py` — implementación `ContextStore` con `sqlite3` (almacenamiento persistente en `data/cag_context.db`).
- `backend/context_store_json.py` (opcional) — fallback ligero para desarrollo.
- `tests/base/test_context_store.py` — pruebas unitarias de persistencia.
- `tests/base/test_cag_logic.py` — pruebas unitarias del ranking y construcción de prompt.

5) Archivos existentes a modificar
-------------------------------
- `backend/context_store.py` — mantener como interfaz base; documentar el uso de implementaciones concretas.
- `backend/cag.py` — convertir en wrapper del `cag_service` (actualmente placeholder).
- `backend/assistant.py` — integrar llamada a CAG: después de `retrieve_snippets` invocar ranking de contexto y `apply_context` para producir `answer` final; conservar la firma de salida y añadir `context_used` opcionalmente.
- `backend/server.py` — no cambiar endpoints; inyectar instancia concreta de `ContextStore` (p. ej. `context_store = SqliteContextStore()`), mediante una fábrica o configuración para facilitar pruebas.

6) Estrategia de persistencia de contexto
----------------------------------------
- Primera iteración: `SQLite` (módulo `sqlite3` de la stdlib) en `data/cag_context.db`.
  - Tabla mínima: `contexts(id INTEGER PRIMARY KEY, user_id TEXT, key TEXT, value TEXT, created_at TEXT)`.
  - Ventajas: persistencia, sin dependencias externas, fácil de testear y repartir.
- Alternativa (dev): JSON por usuario `data/contexts/{user_id}.json` — útil solo para pruebas locales.

7) Estrategia de recuperación de contexto
----------------------------------------
- API pública en `cag_service`:
  - `list_for_user(user_id)` — devuelve ítems ordenados por `created_at`.
  - `rank_context_for_question(user_id, question, limit=K)` — ranking inicial mediante token-overlap heurístico.
  - Limitar tamaño/longitud de contexto retornado para controlar tokens del prompt.
- Futuro: re-ranking por embeddings si se desea mayor calidad (módulo opcional separado).

8) Integración con el RAG existente
-----------------------------------
- Mantener invocación a `backend.knowledge.retrieve_snippets(question)` tal como está.
- Flujo combinado recomendado:
  1. `snippets = retrieve_snippets(question)` (RAG actual).
  2. `context_items = rank_context_for_question(user_id, question, limit=K_context)`.
  3. `prompt = cag_service.build_augmented_prompt(system_instructions, context_items, snippets, question)`.
  4. `response = llm_client.generate(system, prompt)` (o stub en tests).
  5. Devolver `sources` (ids de snippets) y `context_used` (ids de context_items) sin alterar el formato principal de la respuesta.

9) Pruebas TDD propuestas
-------------------------
- `test_context_store.py`:
  - `test_save_and_list_roundtrip`
  - `test_persistence_across_instances`
- `test_cag_logic.py`:
  - `test_rank_context_simple_overlap`
  - `test_build_augmented_prompt_truncation`
  - `test_apply_context_returns_base_when_empty`
- `test_assistant_integration.py` (con stubs/mocks):
  - `test_answer_includes_context_used_and_sources`

10) Escenarios BDD propuestos (doc en `docs/bdd/cag.feature`)
------------------------------------------------------------
- Guardar contexto de usuario
  - Given usuario X
  - When POST `/api/context` con key K y value V
  - Then responde 201 y contexto persistido

- Recuperar contexto del usuario
  - Given contexto guardado para X
  - When GET `/api/context?user_id=X`
  - Then devuelve items ordenados por fecha

- Responder pregunta usando CAG + RAG
  - Given documentos relevantes en knowledge base y contexto A,B para X
  - When POST `/api/ask` con pregunta Q
  - Then la respuesta incluye `sources` (RAG) y `context_used` (ids)

- Sin contexto mantiene comportamiento actual
  - Given sin contexto para X
  - When pregunta Q
  - Then la respuesta es igual al comportamiento RAG actual (compatibilidad hacia atrás)

11) Riesgos técnicos y mitigaciones
----------------------------------
- Riesgo: romper flujo RAG existente / alterar contrato API.
  - Mitigación: mantener campos existentes; añadir solo campos opcionales (`context_used`). No cambiar endpoint `/api/ask` ni formato obligatorio.

- Riesgo: aumento de latencia por pasos adicionales.
  - Mitigación: limitar número de context items y longitud total; usar ranking barato (overlap) en primera iteración; establecer timeouts en llamadas a LLM.

- Riesgo: prompts demasiado largos / límites de tokens.
  - Mitigación: truncar y priorizar contexto; recortar documentos si exceden umbral; documentar límites.

- Riesgo: concurrencia / bloqueo en DB (SQLite).
  - Mitigación: usar accesos transaccionales y reintentos en caso de `OperationalError` por concurrencia; mantener writes cortos.

- Riesgo: inseguridad / PII en contexto.
  - Mitigación: validar/sanitizar datos antes de almacenar; documentar responsabilidad del usuario/desarrollador.

12) Decisión humana tomada
-------------------------
- Se aprueba el diseño propuesto.
- Implementación incremental para evitar cambios masivos y facilitar revert/rollback.
- Se usará `SQLite` (biblioteca estándar de Python) para la persistencia inicial del contexto.
- CAG complementará al RAG existente; no se reemplaza la funcionalidad de recuperación de documentos.

Apéndice — Notas operativas
---------------------------
- Evitar llamar al LLM real desde pruebas unitarias; usar `backend/llm_client.py` con una implementación stub en tests.
- Documentar en `docs/tdd/plan-tdd.md` las pruebas nuevas que se añadirán y su orden de implementación.

Fin del documento.
