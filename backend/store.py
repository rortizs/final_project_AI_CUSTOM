from backend.context_store_sqlite import SqliteContextStore

# singleton context store used by server and assistant to avoid circular imports
context_store = SqliteContextStore()
