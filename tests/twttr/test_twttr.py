import pytest 
from twttr import shorten
def test_shorten():
	assert shorten("hello") == "hll"
	assert shorten("heLlo") == "hLl"
	assert shorten("hEllO") == "hll"
	assert shorten("hEllo") == "hll"
	assert shorten("hEllO1") == "hll1"
	assert shorten("hEllO.") == "hll."