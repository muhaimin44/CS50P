import pytest
from plates import is_valid

def test_is_valid():
	assert is_valid("0909909") == False
	assert is_valid("A90990") == False
	assert is_valid("AA0990") == False
	assert is_valid("AA9090") == True
	assert is_valid("AA99A0") == False
	assert is_valid("AA90") == True
	assert is_valid("AA909.") == False
	assert is_valid("AA90900") == False