# Key-value store

Exercise repository for session 11: merge conflicts.

## Interface

- `set(key, value)`: stores the value under the key.
- `get(key, default=None)`: returns the value. If the key does not exist, returns `default` if given, otherwise raises `KeyError`.
- `delete(key)`: removes the key.

## Run the tests

```
pytest
```
