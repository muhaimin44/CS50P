import pytest
from working import convert
def test_convert():
	assert convert("12 AM to 1 PM") == "00:00 to 13:00"
	assert convert("9:00 AM to 1:30 PM") == "09:00 to 13:30"
	assert convert("10 PM to 10 PM") == "22:00 to 22:00"

def test_error():
	with pytest.raises(ValueError):
		convert("10 PM 10 PM")
	with pytest.raises(ValueError):
		convert("13 PM to 10 PM")