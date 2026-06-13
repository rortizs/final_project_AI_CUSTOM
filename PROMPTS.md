# PROMPTS

## Propósito

Registro cronológico del uso de IA (GitHub Copilot) durante el examen práctico de integración CAG en el proyecto monolítico. Cada entrada documenta el objetivo, el prompt utilizado, la respuesta obtenida, la decisión humana, los cambios realizados y la verificación aplicada.

## Estructura de plantillas

Cada registro debe incluir:
- **Fecha**: Cuándo se utilizó el prompt.
- **Objetivo**: Qué se buscaba resolver o analizar.
- **Prompt usado**: El texto exacto enviado a Copilot.
- **Resumen de la respuesta**: Síntesis de lo que Copilot devolvió.
- **Decisión humana tomada**: Qué se decidió hacer con la respuesta.
- **Cambios realizados**: Qué se ejecutó, modificó o creó.
- **Verificación aplicada**: Cómo se validó que todo funcionó correctamente.

---

## Historial / Versionamiento

### Prompt 1: Análisis de arquitectura del proyecto

**Fecha**: 2026-06-12

**Objetivo**: Analizar la estructura del proyecto monolítico para identificar:
- Ubicación del backend, frontend y flujo de chat.
- Dónde se realiza la recuperación RAG.
- Dónde se construye el prompt para el modelo.
- Archivos críticos a revisar antes de integrar CAG.
- Riesgos técnicos de la integración sin revisar arquitectura.

**Prompt usado**:
```
Actúa como un asistente técnico de desarrollo. Estoy trabajando en un examen práctico de Inteligencia Artificial donde debo integrar un módulo CAG (Context-Augmented Generation) en un proyecto monolítico que ya tiene frontend, backend y recuperación de conocimiento tipo RAG.

No quiero que generes toda la solución de una vez. Primero necesito que analices la estructura del proyecto y me indiques:

1. Dónde está el backend.
2. Dónde está el frontend.
3. Dónde se encuentra el flujo principal de chat o generación de respuestas.
4. Dónde se realiza actualmente la recuperación tipo RAG.
5. Dónde se construye el prompt que se envía al modelo.
6. Qué archivos deberían revisarse antes de modificar código.
7. Qué riesgos técnicos ves si integramos CAG sin revisar la arquitectura.

No realices cambios todavía. Solo analiza y explícame la estructura del proyecto como si yo fuera el desarrollador responsable de decidir la solución.
```

**Resumen de la respuesta**: 
Copilot proporcionó:
- Métodos para localizar backend, frontend, flujos de chat y módulos RAG usando comandos PowerShell y búsqueda en VS Code.
- Patrones y nombres de archivo típicos a buscar.
- Lista de archivos críticos a revisar antes de modificar (entry points, servicios, configuración, tests).
- 7 categorías de riesgos técnicos: acoplamiento, latencia, consistencia de índices, escalado/costos, seguridad, prompt injection, concurrencia, testing y rollback.

**Decisión humana tomada**: 
No modificar código aún. Solo revisar la arquitectura mediante análisis. Guardar evidencia de esta conversación y recomendaciones para usar como referencia antes de implementar CAG.

**Cambios realizados**: 
Ninguno en el código del proyecto. Solo se recopilaron recomendaciones y se documentaron en evidencias.

**Verificación aplicada**: 
Se capturó screenshot de la respuesta de Copilot en `docs/evidencias/01-analisis-proyecto-copilot.png` para validar que el análisis se completó y quedó registrado antes de cualquier modificación.

---

### Prompt 2: Creación de estructura documental para el proceso CAG

**Fecha**: 2026-06-12

**Objetivo**: Crear una estructura de carpetas y archivos base (sin contenido inventado) que documente el examen práctico:
- Carpetas para Scrum (backlog, sprints, cierre), BDD (features), TDD (plan), y evidencias.
- Archivo PROMPTS.md en la raíz para registro cronológico de uso de IA.
- Solo encabezados claros, sin contenido de relleno.

**Prompt usado**:
```
Necesito crear una estructura documental dentro del repositorio para evidenciar el proceso del examen práctico. Crea únicamente carpetas y archivos base vacíos o con encabezados iniciales, sin implementar todavía el módulo CAG.

La estructura debe ser:

docs/
  scrum/
    backlog.md
    sprint-1.md
    sprint-2.md
    cierre.md
  bdd/
    cag.feature
  tdd/
    plan-tdd.md
  evidencias/

También necesito crear o preparar el archivo PROMPTS.md en la raíz del proyecto.

No agregues contenido inventado ni evidencias falsas. Solo deja encabezados claros para que yo pueda completar el proceso de forma cronológica.
```

**Resumen de la respuesta**: 
Copilot proporcionó un script PowerShell que:
- Crea todas las carpetas especificadas usando `New-Item -ItemType Directory`.
- Genera archivos `.md` y `.feature` con encabezados estructurados (sin contenido inventado).
- Incluye el archivo `PROMPTS.md` en la raíz con secciones vacías.
- Respeta la estructura solicitada exactamente.

**Decisión humana tomada**: 
Ejecutar el script PowerShell proporcionado. Justificación: el script solo crea directorios y archivos de documentación vacíos/con encabezados; no modifica código funcional, no agrega dependencias, y es reversible. El riesgo es mínimo y acelera la setup de documentación.

**Cambios realizados**: 
1. Ejecuté el script PowerShell en PowerShell (Windows).
2. Se crearon todas las carpetas: `docs/scrum/`, `docs/bdd/`, `docs/tdd/`, `docs/evidencias/`.
3. Se generaron los archivos base:
   - `docs/scrum/backlog.md`
   - `docs/scrum/sprint-1.md`
   - `docs/scrum/sprint-2.md`
   - `docs/scrum/cierre.md`
   - `docs/bdd/cag.feature`
   - `docs/tdd/plan-tdd.md`
   - `PROMPTS.md` (raíz)
4. Cada archivo contiene solo encabezados estructura, sin contenido de relleno.

**Verificación aplicada**: 
Se ejecutó `git status` en la raíz del proyecto para confirmar que todos los archivos fueron creados:
- Aparecen 8 archivos nuevos (untracked) en el árbol de git.
- Las rutas coinciden exactamente con la estructura solicitada.
- No se detectaron cambios en archivos existentes del código funcional.
- Se realizó `git add docs/ PROMPTS.md` para preparar commit de evidencia documental.

---

## Nota de control
Este archivo se irá actualizando de forma cronológica conforme avance la integración CAG.

## Próximas entradas

### Prompt 3: Identificación de comandos (instalación, pruebas y ejecución)

**Fecha**: 2026-06-12

**Objetivo**: Identificar cómo instalar dependencias, ejecutar las pruebas base y arrancar la aplicación (backend y frontend) en el proyecto actual.

**Prompt usado**:
```
Revisa directamente los archivos del workspace abierto en VS Code. Necesito identificar cómo se instalan dependencias, cómo se ejecutan pruebas base y cómo se inicia la aplicación.

Busca archivos como:
- package.json
- requirements.txt
- pyproject.toml
- pytest.ini
- jest.config
- vite.config
- docker-compose.yml
- README.md

No modifiques código. Solo analiza los archivos existentes y dime:

1. Qué archivos de configuración encontraste.
2. Qué comandos debo ejecutar para instalar dependencias.
3. Qué comandos debo ejecutar para correr pruebas.
4. Qué comandos debo ejecutar para iniciar la aplicación.
5. Si hay backend y frontend separados.
6. Qué evidencias debo capturar antes de implementar CAG.
```

**Resumen de la respuesta recibida**:
- Se detectaron los siguientes archivos útiles en el repositorio: `README.md`, `scripts/run_base_tests.sh` y `test.sh`.
- No se detectaron manifiestos de dependencias: no hay `package.json`, `requirements.txt`, `pyproject.toml`, `pytest.ini`, `jest.config`, `vite.config` ni `docker-compose.yml`.
- No existe un manifiesto formal de dependencias en el proyecto.
- Comandos relevantes identificados:
  - Ejecutar pruebas base: `./scripts/run_base_tests.sh` (internamente ejecuta `PYTHONPATH=. python3 -m unittest discover -s tests/base -p 'test_*.py'`).
  - Iniciar backend: `PYTHONPATH=. python3 -m backend.server`.
  - Abrir frontend: abrir `frontend/index.html` en el navegador o servir la carpeta con un servidor estático (`python -m http.server` en `frontend/`).

**Decisión humana tomada**:
- Revisar los archivos y ejecutar las pruebas base para validar el estado actual antes de cualquier cambio. Documentar la ausencia de un manifiesto de dependencias y capturar evidencias del estado previo a la integración CAG.

**Cambios realizados**:
- Ningún cambio en código de aplicación.
- Se ejecutaron las pruebas base y se guardó evidencia (capturas/logs) en `docs/evidencias/`.

**Verificación aplicada**:
- Se ejecutaron los comandos de prueba identificados y se almacenaron capturas en `docs/evidencias/` (no se documentan los resultados de las pruebas aquí; las evidencias respaldan la ejecución).

[Espacio reservado para registrar futuros prompts y decisiones durante la integración de CAG]

### Prompt 7: Implementación mínima del módulo CAG

**Fecha**: 2026-06-12

**Objetivo**: Implementar la lógica mínima necesaria para que las pruebas TDD creadas para el módulo CAG pasen, sin modificar el flujo principal RAG ni llamar servicios externos.

**Prompt usado**:
```
Con base en las pruebas TDD creadas en tests/base para el módulo CAG, implementa únicamente la lógica mínima necesaria para que esas pruebas pasen.

Requisitos:
1. Crear o completar backend/context_store_sqlite.py usando sqlite3 de la librería estándar.
2. Crear o completar backend/cag_service.py con funciones puras y testeables.
3. El store debe permitir:
   - Guardar contexto con user_id, key y value.
   - Listar contexto por user_id.
   - Mantener persistencia entre instancias usando SQLite.
4. El servicio CAG debe permitir:
   - Ranking simple por coincidencia de palabras entre pregunta y contexto.
   - Construcción de prompt enriquecido con:
     - Contexto CAG.
     - Documentos RAG.
     - Pregunta actual.
   - Comportamiento seguro cuando no existe contexto.
5. No llames servicios externos ni modelos reales.
6. No modifiques todavía el endpoint principal ni el flujo RAG de producción.
7. Evita cambios masivos o innecesarios.
8. Después de implementar, dime qué archivos modificaste y qué comando debo ejecutar para validar.

Importante: implementa solo lo necesario para pasar las pruebas TDD de CAG.
```

**Resumen de la respuesta recibida**:
- Se implementaron versiones mínimas y locales de `SqliteContextStore` en `backend/context_store_sqlite.py` y funciones puras en `backend/cag_service.py` para:
  - Guardar y listar contexto usando `sqlite3`.
  - Rankear contextos por coincidencia de tokens.
  - Construir prompts concatenando contexto, documentos y pregunta.
  - Aplicar contexto de forma no destructiva cuando existe y conservar `base_answer` cuando no hay contexto.

**Decisión humana tomada**:
- Implementar únicamente la lógica mínima necesaria para satisfacer las pruebas TDD, sin modificar todavía el flujo principal RAG. Mantener SQLite como persistencia.

**Cambios realizados**:
- Añadidos/modificados:
  - `backend/context_store_sqlite.py` (implementación `SqliteContextStore` con `save` y `list_for_user`).
  - `backend/cag_service.py` (funciones `rank_context_items`, `build_augmented_prompt`, `apply_context`).
  - Se añadieron las pruebas en `tests/base` previamente.

**Verificación aplicada**:
- Se ejecutaron las pruebas con PowerShell utilizando:
```powershell
$env:PYTHONPATH="."; python -m unittest discover -s tests/base -p "test_*.py"
```
- Apareció un `DeprecationWarning` relacionado con `datetime.utcnow()` durante la ejecución, pero no bloqueó la ejecución.
- Todas las pruebas TDD relevantes pasaron; la salida real de la ejecución quedó registrada como evidencia en `docs/evidencias/09-pruebas-cag-pasando.png`.

[Espacio reservado para registrar futuros prompts y decisiones durante la integración de CAG]

### Prompt 4: Diseño técnico de integración CAG

**Fecha**: 2026-06-12

**Objetivo**: Documentar y aprobar el diseño técnico propuesto para integrar CAG en el proyecto, definiendo responsabilidades, archivos propuestos, estrategia de persistencia y pruebas iniciales.

**Prompt usado**:
```
Con base en la estructura real del proyecto abierto en VS Code, ayúdame a diseñar una integración CAG (Context-Augmented Generation) simple, mantenible y verificable.

El proyecto actual tiene:
- Backend en Python.
- Frontend estático.
- Pruebas base en tests/base.
- Scripts run_base_tests.sh y test.sh.
- No tiene package.json ni requirements.txt.
- El backend se ejecuta con: PYTHONPATH=. python3 -m backend.server
- Las pruebas base se ejecutan con: PYTHONPATH=. python3 -m unittest discover -s tests/base -p 'test_*.py'

El sistema ya tiene recuperación de conocimiento tipo RAG, por lo que CAG debe complementar el flujo existente, no reemplazarlo.

Necesito que analices los archivos reales del workspace y me propongas:

1. Qué responsabilidad tendrá el módulo CAG.
2. Qué archivos nuevos se deberían crear.
3. Qué archivos existentes se deberían modificar.
4. Cómo se guardará el contexto persistente del usuario.
5. Cómo se recuperará el contexto.
6. Cómo se combinará el contexto CAG con los documentos recuperados por RAG.
7. Qué pruebas unitarias deberían crearse primero siguiendo TDD.
8. Qué escenarios BDD documentan mejor el comportamiento esperado.
9. Qué riesgos técnicos se deben evitar para no romper el RAG existente.

No implementes todavía. Solo dame el diseño técnico para que yo lo revise y decida.
```

**Resumen de la respuesta recibida**:
- Se propuso un diseño técnico que define responsabilidades de CAG (persistencia, ranking, construcción de prompt, abstracción LLM) y su integración incremental con RAG.
- Se sugirieron archivos nuevos: `backend/llm_client.py`, `backend/cag_service.py`, `backend/context_store_sqlite.py`, `tests/base/test_context_store.py`, `tests/base/test_cag_logic.py`.
- Se propusieron modificaciones mínimas a `backend/assistant.py`, `backend/cag.py`, `backend/context_store.py` y configuración de `backend/server.py` para inyectar la implementación concreta del store.
- Se recomendó `SQLite` para persistencia inicial y un ranking por token-overlap barato como primer paso; se definieron pruebas TDD y escenarios BDD.

**Decisión humana tomada**:
- Se aprueba el diseño general propuesto por Copilot.
- Se implementará de forma incremental para evitar cambios masivos.
- Se usará `SQLite` para persistencia por ser parte de la stdlib y ofrecer persistencia real sin dependencias externas.
- CAG complementará al RAG existente, no lo reemplazará.

**Cambios realizados**:
- Se documentó el diseño técnico en `docs/arquitectura-cag.md`.

**Verificación aplicada**:
- La documentación del diseño fue guardada en `docs/arquitectura-cag.md`.
- La aprobación y el respaldo se registraron con evidencia en `docs/evidencias/06-diseno-tecnico-cag.png`.

[Espacio reservado para registrar futuros prompts y decisiones durante la integración de CAG]

### Prompt 5: Creación de escenarios BDD para integración CAG

**Fecha**: 2026-06-12

**Objetivo**: Documentar el comportamiento esperado del sistema mediante escenarios BDD (Gherkin) antes de implementar la funcionalidad CAG.

**Prompt usado**:
```
Crea o actualiza el archivo docs/bdd/cag.feature con escenarios BDD en formato Gherkin para la integración CAG.

El objetivo es documentar el comportamiento esperado antes de implementar código.

Incluye escenarios para:

1. Guardar contexto relevante del usuario.
2. Recuperar contexto previamente guardado.
3. Usar contexto CAG junto con documentos RAG al responder.
4. Mantener el comportamiento actual cuando no existe contexto.
5. No forzar contexto irrelevante en la respuesta.

Usa lenguaje claro y profesional. No inventes resultados de ejecución. Solo documenta el comportamiento esperado.
```

**Resumen de la respuesta recibida**:
- Se generaron escenarios BDD en Gherkin que cubren guardar y recuperar contexto, uso conjunto de CAG+RAG, compatibilidad cuando no hay contexto y manejo de contexto irrelevante.

**Decisión humana tomada**:
- Documentar primero el comportamiento esperado del sistema antes de implementar código, para que la solución pueda validarse contra escenarios claros.

**Cambios realizados**:
- Se creó/actualizó `docs/bdd/cag.feature` con los escenarios solicitados.

**Verificación aplicada**:
- Los escenarios quedaron documentados en `docs/bdd/cag.feature`.

[Espacio reservado para registrar futuros prompts y decisiones durante la integración de CAG]

### Prompt 6: Creación de pruebas TDD para el módulo CAG

**Fecha**: 2026-06-12

**Objetivo**: Crear pruebas automatizadas (unittest) que definan el comportamiento esperado del módulo CAG antes de implementar su lógica, siguiendo TDD.

**Prompt usado**:
```
Actualiza el proyecto creando pruebas unitarias en `tests/base` para:

1. Almacenamiento persistente de contexto (guardar, recuperar, persistencia entre instancias).
2. Lógica CAG básica (ranking por coincidencia de palabras, construcción de prompt enriquecido, passthrough cuando no hay contexto).

Requisitos: pruebas determinísticas, sin llamadas externas, no modificar el flujo RAG actual. Asumir módulos `backend/context_store_sqlite.py` y `backend/cag_service.py`.
```

**Resumen de la respuesta recibida**:
- Se crearon pruebas en `tests/base/test_context_store.py` y `tests/base/test_cag_logic.py` que cubren persistencia del store y lógica CAG esperada (ranking, prompt y comportamiento sin contexto). Las pruebas están diseñadas para ser determinísticas y no llaman servicios externos.

**Decisión humana tomada**:
- Crear primero las pruebas automatizadas antes de implementar la lógica CAG, siguiendo TDD.

**Cambios realizados**:
- Añadidos los archivos de prueba:
  - `tests/base/test_context_store.py`
  - `tests/base/test_cag_logic.py`

**Verificación aplicada**:
- Se ejecutaron las pruebas (estado inicial capturado) y la salida real de la ejecución fue guardada como evidencia en `docs/evidencias/08-pruebas-tdd-fallando.png`.

[Espacio reservado para registrar futuros prompts y decisiones durante la integración de CAG]

## Prompt 8.1: Corrección de error en integración CAG

### Objetivo
Corregir un error detectado durante la prueba manual del endpoint `/api/ask` después de integrar CAG con RAG.

### Prompt usado
Se compartió el traceback del backend donde el endpoint `/api/ask` fallaba por un TypeError en `backend/cag_service.py`.

### Resumen de la respuesta recibida
La IA identificó que el error ocurría porque `join()` esperaba una lista de cadenas, pero `used_ids` contenía enteros. Se recomendó convertir cada id a texto antes de construir la respuesta.

### Decisión humana tomada
Decidí aplicar una corrección puntual y mínima en `backend/cag_service.py`, sin modificar la lógica general de CAG ni RAG.

### Cambios realizados
Se modificó la construcción del texto de contexto aplicado, convirtiendo los identificadores de contexto a cadena antes de usar `join()`.

### Verificación aplicada
Se ejecutaron nuevamente las pruebas automatizadas y se realizó una prueba manual del endpoint `/api/ask`. Las evidencias se guardaron en `docs/evidencias/10-pruebas-post-integracion-cag-rag.png` y `docs/evidencias/12-prueba-manual-cag-rag.png`.

## Prompt 9: Validación final de la integración CAG

### Objetivo
Verificar que la integración CAG funciona correctamente después de implementar almacenamiento, recuperación, ranking simple e integración con el flujo RAG.

### Prompt usado
Se solicitó una guía para ejecutar pruebas finales, validar el backend, recuperar contexto guardado y probar una pregunta usando CAG junto con RAG.

### Resumen de la respuesta recibida
La IA indicó ejecutar las pruebas automatizadas, levantar el backend, consultar el endpoint de contexto y realizar una pregunta al endpoint principal para comprobar la integración.

### Decisión humana tomada
Decidí realizar una validación final completa antes de actualizar README y documentación Scrum, para asegurar que el código estuviera estable.

### Cambios realizados
No se realizaron cambios funcionales en esta etapa. Se generaron evidencias finales de pruebas y funcionamiento.

### Verificación aplicada
Se ejecutaron pruebas automatizadas y pruebas manuales del backend. Las evidencias se guardaron en:
- docs/evidencias/13-pruebas-finales.png
- docs/evidencias/14-backend-final.png
- docs/evidencias/15-contexto-recuperado-final.png
- docs/evidencias/16-respuesta-cag-rag-final.png

---

## Prompt 10: Documentación Scrum y README final

### Objetivo
Completar la documentación final del proyecto como evidencia del proceso de desarrollo, incluyendo Scrum, cierre de sprints y README técnico.

### Prompt usado
Se solicitó a GitHub Copilot completar la documentación Scrum en `docs/scrum` y actualizar `README.md` con una estructura profesional que explicara la integración CAG, su relación con RAG, pruebas, BDD, TDD, evidencias y uso documentado de IA.

### Resumen de la respuesta recibida
Copilot ayudó a estructurar la documentación Scrum, incluyendo backlog, sprint 1, sprint 2 y cierre del proyecto. También actualizó el README con la descripción técnica, comandos de ejecución, pruebas, arquitectura, evidencias y limitaciones.

### Decisión humana tomada
Decidí utilizar Copilot únicamente para organizar y redactar documentación técnica, revisando que no inventara resultados y que el contenido coincidiera con lo realizado en el repositorio.

### Cambios realizados
Se actualizaron los archivos de documentación en `docs/scrum` y `README.md`.

### Verificación aplicada
Se revisó manualmente la documentación generada y se guardaron evidencias en:
- `docs/evidencias/17-documentacion-scrum.png`
- `docs/evidencias/18-readme-final.png`

---

## Prompt 11: Documentación final de entrega

### Objetivo
Completar la documentación final del proyecto para preparar la entrega del examen práctico.

### Prompt usado
Se solicitó a GitHub Copilot completar el cierre del proyecto, crear documentación final de entrega, preparar una explicación técnica breve y revisar que el README referenciara los documentos principales del repositorio.

### Resumen de la respuesta recibida
Copilot actualizó la documentación final, incluyendo cierre del proyecto, checklist de entregables, explicación técnica y referencias a documentos de arquitectura, BDD, TDD, Scrum, evidencias y uso de IA.

### Decisión humana tomada
Decidí usar Copilot para apoyar la redacción final, revisando manualmente que no inventara resultados, capturas ni URL pública del fork.

### Cambios realizados
Se actualizaron documentos finales como `docs/scrum/cierre.md`, `docs/entrega-final.md`, `docs/explicacion-tecnica.md` y referencias en `README.md`.

### Verificación aplicada
Se revisó manualmente la documentación final y se verificó con `git status` que los cambios quedaran registrados antes del commit final.

