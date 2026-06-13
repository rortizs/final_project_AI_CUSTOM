import unittest

from backend.cag_service import rank_context_items, build_augmented_prompt, apply_context


class TestCAGLogic(unittest.TestCase):
    def test_rank_context_simple_overlap(self):
        context_items = [
            {'id': 'c1', 'key': 'pref', 'value': 'prefer formal tone'},
            {'id': 'c2', 'key': 'pref', 'value': 'prefer concise answers'},
        ]
        question = 'I prefer concise answers about configuration'
        ranked = rank_context_items(context_items, question, limit=2)
        self.assertEqual([item['id'] for item in ranked], ['c2', 'c1'])

    def test_build_augmented_prompt_contains_context_and_snippets(self):
        system = 'System instructions.'
        context_items = [{'id': 'c1', 'key': 'pref', 'value': 'prefer formal tone'}]
        snippets = [{'id': 's1', 'title': 'Doc1', 'content': 'Step 1: do X'}]
        question = 'How to do X?'
        prompt = build_augmented_prompt(system, context_items, snippets, question, max_length=1000)
        self.assertIn('prefer formal tone', prompt)
        self.assertIn('Step 1: do X', prompt)
        self.assertIn('How to do X?', prompt)

    def test_apply_context_returns_base_when_no_context(self):
        base_answer = 'Base answer'
        result = apply_context('user1', 'Q', base_answer, [])
        self.assertEqual(result, base_answer)


if __name__ == '__main__':
    unittest.main()
