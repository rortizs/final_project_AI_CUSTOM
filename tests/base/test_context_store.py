import os
import tempfile
import unittest

from backend.context_store_sqlite import SqliteContextStore


class TestContextStore(unittest.TestCase):
    def setUp(self):
        # use a temporary file for sqlite DB so tests are isolated and deterministic
        tf = tempfile.NamedTemporaryFile(delete=False)
        self.db_path = tf.name
        tf.close()
        self.store = SqliteContextStore(self.db_path)

    def tearDown(self):
        try:
            os.remove(self.db_path)
        except OSError:
            pass

    def test_save_and_list_roundtrip(self):
        self.store.save('user1', 'k1', 'v1')
        items = self.store.list_for_user('user1')
        self.assertTrue(any(item.get('key') == 'k1' and item.get('value') == 'v1' for item in items))

    def test_persistence_across_instances(self):
        self.store.save('user2', 'k2', 'v2')
        # create a new instance pointing to the same DB file
        store2 = SqliteContextStore(self.db_path)
        items = store2.list_for_user('user2')
        self.assertTrue(any(item.get('key') == 'k2' and item.get('value') == 'v2' for item in items))


if __name__ == '__main__':
    unittest.main()
