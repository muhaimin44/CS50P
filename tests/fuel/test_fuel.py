import pytest
from fuel import convert
from fuel import gauge

def test_convert():
	assert convert("3/4") == 75
	assert convert("2/4") == 50
	assert convert("1/4") == 25

def test_gauge():
	assert gauge(1) == "E"
	assert gauge(10) == "10%"
	assert gauge(99) == "F"

def test_error():
	with pytest.raises(ValueError):
		convert("cat")
	with pytest.raises(ValueError):
		convert("4/3")
	with pytest.raises(ValueError):
		convert("-3/4")
	with pytest.raises(ZeroDivisionError):
		convert("3/0")