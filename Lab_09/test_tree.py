"""Tests for tree_tools.count_tips.
Run with:   python3 test_tree.py      (or: pytest -q)
"""
from tree_tools import count_tips


def test_two_tips():
    assert count_tips("(A,B);") == 2
def test_four_tips():
    assert count_tips("((A,B),(C,D));") == 4
def test_three_tips():
    assert count_tips("(A,(B,C));") == 3
