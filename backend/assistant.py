from backend.knowledge import retrieve_snippets
from backend.store import context_store
from backend import cag_service


def answer_question(user_id, question):
    # ensure user_id is present
    uid = user_id or "default"

    snippets = retrieve_snippets(question)

    if not snippets:
        return {
            "user_id": uid,
            "answer": "No encontre informacion suficiente en la base de conocimiento del curso.",
            "sources": [],
            "context_used": [],
        }

    source_text = " ".join(item["content"] for item in snippets)
    base_answer = f"Segun la base de conocimiento del curso: {source_text}"

    # retrieve persistent context for the user (may be empty)
    try:
        user_context = context_store.list_for_user(uid)
    except Exception:
        user_context = []

    # rank and select context items relevant to the question
    ranked = cag_service.rank_context_items(user_context, question, limit=3)

    # build augmented prompt (not sent to external LLM in this minimal implementation)
    # system_instructions left empty for now
    _ = cag_service.build_augmented_prompt("", ranked, snippets, question)

    # apply context minimally to the base answer
    final_answer = cag_service.apply_context(uid, question, base_answer, ranked)

    context_used_ids = [c.get('id') for c in ranked if c.get('id')]

    return {
        "user_id": uid,
        "answer": final_answer,
        "sources": [item["id"] for item in snippets],
        "context_used": context_used_ids,
    }
