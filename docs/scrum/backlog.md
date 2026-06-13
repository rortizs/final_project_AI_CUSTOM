# Backlog

- Fecha: 2026-06-12
- Responsable: Equipo de desarrollo

## Objetivos

- Integrar un módulo CAG (Context-Augmented Generation) al sistema existente sin reemplazar la recuperación RAG actual.
- Añadir persistencia de contexto de usuario y uso de contexto para enriquecer respuestas.
- Documentar el proceso con BDD, TDD y evidencias claras.

## Ítems de trabajo

- Analizar la arquitectura existente de backend, frontend y RAG.
- Crear documentación inicial de Scrum y estructura de archivos en `docs/`.
- Definir escenarios BDD para la funcionalidad CAG.
- Crear pruebas unitarias TDD para el nuevo módulo CAG.
- Implementar persistencia de contexto con SQLite y servicio CAG básico.
- Integrar CAG en el flujo de respuestas del backend sin alterar RAG.
- Verificar el sistema mediante pruebas unitarias y pruebas manuales.
