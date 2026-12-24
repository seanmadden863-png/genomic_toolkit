"""Tests for tree_tools.count_tips.
Run with:   python3 test_tree.py      (or: pytest -q)
"""
from genomic_toolkit.tree_tools import count_tips


def test_two_tips():
    assert count_tips("(A,B);") == 2
    

def test_four_tips():
    assert count_tips("((A,B),(C,D));") == 4
    


def test_three_tips():
    assert count_tips("(A,(B,C));") == 3

def test_single_tip():
    assert count_tips("A;") == 1

def custom_tree_tips():
    assert count_tips("(((Sean,Madden),Test),With, 5);")
    


if __name__ == "__main__":
    test_two_tips()
    test_four_tips()
    test_three_tips()
    print("all tests passed")
