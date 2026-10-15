"""tree_tools -- count the tips (leaves) of a Newick tree.

Provides helper functions to extract information from Newick tree strings.
"""

def count_tips(newick):
    """Return the number of tips (leaf labels) in a Newick tree string."""
    cleaned = newick.replace("(", "").replace(")", "").replace(";", "")
    labels = [label.strip() for label in cleaned.split(",") if label.strip()]
    return len(labels)