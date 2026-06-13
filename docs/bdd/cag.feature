Feature: Context-Augmented Generation (CAG) integration
  Document expected behavior for storing, retrieving and using user context
  in combination with the existing RAG document retrieval.

  Background:
    Given the system has the existing RAG knowledge base

  Scenario: Guardar contexto relevante del usuario
    Given a user with id "user-123"
    When the client POSTs to "/api/context" with body:
      | user_id | user-123 |
      | key     | preference |
      | value   | prefer formal tone |
    Then the API responds with HTTP 201
    And the response contains an acknowledgement of the saved context

  Scenario: Recuperar contexto previamente guardado
    Given context exists for user "user-123" with at least one item
    When the client GETs "/api/context?user_id=user-123"
    Then the API responds with HTTP 200 and a JSON payload containing a list of context items
    And the items are ordered by creation time (most recent last or documented ordering)

  Scenario: Usar contexto CAG junto con documentos RAG al responder
    Given user "user-123" has context items relevant to question "¿Cómo configuro X?"
    And the knowledge base contains documents relevant to the same question
    When the client POSTs to "/api/ask" with body:
      | user_id | user-123 |
      | question | ¿Cómo configuro X? |
    Then the response includes a `sources` array referencing the RAG document ids
    And the response includes a `context_used` field listing ids of the context items applied
    And the returned answer integrates information from user context and RAG documents in a coherent manner

  Scenario: Mantener el comportamiento actual cuando no existe contexto
    Given user "user-456" has no stored context
    When the client POSTs to "/api/ask" with a question
    Then the response is produced based on RAG document retrieval only
    And the `context_used` field is empty or omitted

  Scenario: No forzar contexto irrelevante en la respuesta
    Given user "user-789" has context items that are unrelated to question "Q"
    When the client POSTs to "/api/ask" with question "Q"
    Then the response should not include unrelated context items in `context_used`
    And the assistant must not assert facts that originate solely from irrelevant context items
Feature: CAG

# Objetivo:
# Criterios de aceptación:
# Escenarios: (definir aquí los escenarios en Gherkin)
