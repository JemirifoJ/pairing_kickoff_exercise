from lib.participants import *

def test_participants_returns_empty_string():
    people = participants([])
    assert people == ""

def test_participants_returns_one_name_in_string():
    people = participants(["Bart"])
    assert people == "Bart"

def test_participants_returns_two_names_in_string():
    people = participants(["Bart", "Lisa"])
    assert people == "Bart & Lisa"

def test_participants_returns_three_names_in_string():
    people = participants(["Bart", "Lisa", "Maggie"])
    assert people == "Bart, Lisa & Maggie"

