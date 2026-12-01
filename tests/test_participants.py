from lib.participants import *

def test_participants_returns_empty_string():
    people = participants([])
    assert people == ""

