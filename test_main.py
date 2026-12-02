import pytest
from main import load_document


def test_load_document():
    document = load_document("company_policy.txt")

    assert "12 casual leaves" in document

def test_invalid_file_extension():
    with pytest.raises(ValueError):
        load_document("photo.jpg")    
def test_filename_without_extension():
    document = load_document("company_policy")
    assert "12 casual leaves" in document


def test_empty_document(tmp_path):
    empty_file = tmp_path / "empty.txt"
    empty_file.write_text("")

    with pytest.raises(ValueError, match="document is empty"):
        load_document(str(empty_file))        