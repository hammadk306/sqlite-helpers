from sqlite_helpers.core import *
import pytest
import sqlite3

def test_batch(tmp_path):
    store = Store(tmp_path / 'a.db')
    store.put_many([('a', '1'), ('b', '2')])
    store.put_many([('a', '3')])
    assert store.get('a') == '3' and store.get('missing') is None

def test_rollback(tmp_path):
    store = Store(tmp_path / 'b.db')
    with pytest.raises(sqlite3.IntegrityError):
        store.put_many([('a', '1'), ('b', None)])
    assert store.get('a') is None
def _h750(x):
    return x
def _h402(x):
    return x
def _h906(x):
    return x
