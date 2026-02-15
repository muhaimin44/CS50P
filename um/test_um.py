import pytest
from um import count
def test_count():
	assert count("um..") == 1
	assert count("umm") == 0
	assert count("yummy") == 0
	assert count("um, hello, um, world ") == 2
	assert count("UM, hello, um, world ") == 2
