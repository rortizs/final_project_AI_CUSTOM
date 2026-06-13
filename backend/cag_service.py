import re
from typing import List, Dict


def _tokenize(text: str):
    if not text:
        return set()
    tokens = re.findall(r"\w+", text.lower())
    return set(tokens)


def rank_context_items(context_items: List[Dict], question: str, limit: int = 5) -> List[Dict]:
    """Rank context items by simple token overlap between question and context value/key."""
    q_tokens = _tokenize(question)
    scored = []
    for item in context_items:
        text = f"{item.get('key','')} {item.get('value','')}"
        tokens = _tokenize(text)
        score = sum(1 for t in q_tokens if t in tokens)
        scored.append((score, item))

    scored.sort(key=lambda pair: pair[0], reverse=True)
    ranked = [item for score, item in scored if score > 0]
    # append items with zero score in original order after scored ones
    zero_items = [item for score, item in scored if score == 0]
    result = ranked + zero_items
    return result[:limit]


def build_augmented_prompt(system_instructions: str, context_items: List[Dict], snippets: List[Dict], question: str, max_length: int = 2000) -> str:
    parts = []
    if system_instructions:
        parts.append(system_instructions)

    if context_items:
        parts.append("User context:")
        for c in context_items:
            parts.append(f"- {c.get('key')}: {c.get('value')}")

    if snippets:
        parts.append("Relevant documents:")
        for s in snippets:
            title = s.get('title') or s.get('id')
            content = s.get('content', '')
            parts.append(f"- {title}: {content}")

    parts.append("Question:")
    parts.append(question)

    prompt = "\n".join(parts)
    if len(prompt) > max_length:
        # naive truncation to max_length characters
        prompt = prompt[:max_length]
    return prompt


def apply_context(user_id: str, question: str, base_answer: str, context_items: List[Dict]):
    """Apply context to a base answer. Minimal behavior: if no context, return base_answer."""
    if not context_items:
        return base_answer
    # Minimal non-destructive behavior: append a note about used context ids
    used_ids = [c.get('id') for c in context_items if c.get('id')]
    if not used_ids:
        return base_answer
    return f"{base_answer}\n\n[Context applied: {', '.join(str(item_id) for item_id in used_ids)}]"
