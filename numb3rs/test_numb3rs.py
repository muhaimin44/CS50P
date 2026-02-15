import pytest
from numb3rs import validate

def test_validate():
	assert validate("1.1.1.1") == True
	assert validate("1000.1.1.1") == False
	assert validate("cat.1.1.1") == False
	assert validate("230.1000.1000.1000") == False
