# Explicación técnica para defensa oral

## Qué problema resolvía el proyecto

El proyecto resolvía la necesidad de enriquecer las respuestas generadas por un sistema de recuperación de conocimiento RAG con contexto de usuario persistente.

## Qué es CAG en esta solución

CAG es una capa que guarda y reutiliza contexto de usuario para complementar la respuesta, sin reemplazar la búsqueda documental existente.

## Cómo CAG complementa a RAG

RAG continúa recuperando documentos relevantes de la base de conocimiento. CAG añade contexto de usuario relevante a esa información, permitiendo respuestas más personalizadas y coherentes en el contexto de la sesión.

## Cómo se guardó el contexto

El contexto se guardó en SQLite mediante `backend/context_store_sqlite.py`. El endpoint `/api/context` permite almacenar `user_id`, `key` y `value`.

## Cómo se recuperó y usó el contexto

El backend recupera contexto por `user_id`, lo rankea con un criterio simple de coincidencia de palabras con la pregunta actual y lo usa para enriquecer la respuesta generada a partir de los documentos RAG.

## Cómo se aplicó BDD

Se definieron escenarios Gherkin en `docs/bdd/cag.feature` que documentan:

- guardar contexto relevante del usuario
- recuperar contexto previamente guardado
- usar CAG junto con RAG
- mantener comportamiento sin contexto
- evitar usar contexto irrelevante

## Cómo se aplicó TDD

Se crearon pruebas unitarias en `tests/base/test_context_store.py` y `tests/base/test_cag_logic.py` antes de implementar la lógica final. El desarrollo siguió una ruta de pruebas primero para la persistencia y la lógica CAG mínima.

## Qué pruebas validan la solución

- `tests/base/test_context_store.py` valida persistencia y recuperación de contexto en SQLite.
- `tests/base/test_cag_logic.py` valida ranking simple, construcción de prompt y comportamiento sin contexto.

## Qué decisiones humanas se tomaron

- Aprobar el diseño técnico antes de implementar.
- Mantener la integración incremental para no reemplazar RAG.
- Usar SQLite como persistencia porque es parte de la biblioteca estándar y no requiere dependencias externas.
- Documentar BDD y TDD antes de avanzar en la implementación.

## Qué rol tuvo GitHub Copilot como asistente

GitHub Copilot se utilizó como asistente técnico para sugerir diseño y generar estructura de documentación. Todas las decisiones finales y la validación de la solución fueron revisadas y aprobadas por el equipo humano.
