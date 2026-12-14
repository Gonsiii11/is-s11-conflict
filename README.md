# Key-value store

Exercise repository for session 11: merge conflicts.

## Interface

- `set(key, value)`: stores the value under the key.
<<<<<<< HEAD
- `get(key, default=None)`: returns the value, or `default` if the key does not exist.
=======
- `get(key)`: returns the value. Raises `KeyError` if the key does not exist.
>>>>>>> feat/strict-get
- `delete(key)`: removes the key.

## Run the tests

```
pytest
```
