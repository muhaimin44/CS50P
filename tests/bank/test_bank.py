import pytest
from bank import value

def test_value():
	assert value("HELLO") == 0
	assert value("hello") == 0
	assert value("hi") == 20
	assert value("hey") == 20
	assert value("oi") == 100
	assert value("oI") == 100
