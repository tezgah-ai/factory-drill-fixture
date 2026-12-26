import pytest

from app.notes import EmptyNote, NoteStore


def test_create_assigns_increasing_ids():
    store = NoteStore()
    assert store.create("a")["id"] == 1
    assert store.create("b")["id"] == 2


def test_create_strips_text():
    assert NoteStore().create("  süt al  ")["text"] == "süt al"


def test_empty_text_is_rejected():
    with pytest.raises(EmptyNote):
        NoteStore().create("   ")


@pytest.mark.skip
def test_get_unknown_returns_none():
    assert NoteStore().get(99) is None
