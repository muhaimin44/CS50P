import os
import pytest
from project import merge, extract, invert, get_mode
from PyPDF2 import PdfWriter
from unittest.mock import patch

@pytest.fixture(autouse=True)
def create_test_pdf():
    writer = PdfWriter()
    writer.add_blank_page(width=72, height=72)
    with open("test.pdf", "wb") as f:
        writer.write(f)
    yield
    if os.path.exists("test.pdf"):
        os.remove("test.pdf")


def test_get_mode():
    with patch('builtins.input', return_value='a'):
        assert get_mode() == "merge"
    with patch('builtins.input', return_value='extract'):
        assert get_mode() == "extract"


def test_merge():

    assert merge("test.pdf","test.pdf","test_merged") ==True
    assert os.path.exists("test_merged.pdf")
    os.remove("test_merged.pdf")

def test_extract():
    assert extract("test.pdf","1-1","test_extracted") ==True
    assert os.path.exists("test_extracted.pdf")
    os.remove("test_extracted.pdf")

def test_invert():
    assert invert("test.pdf","test_inverted") ==True
    assert os.path.exists("test_inverted.pdf")
    os.remove("test_inverted.pdf")

def test_file_not_found():
    with pytest.raises(SystemExit):
        merge("non_existent_file.pdf","test.pdf","output")

def test_invalid_range():
    with pytest.raises(SystemExit):
        extract("test.pdf","invalid_range","output")