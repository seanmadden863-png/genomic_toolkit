"""
This file opens a pdb file and counts the atoms, residues, and residue chains

"""

def atom_records(path):
    """Yield the whitespace-split fields of each ATOM line in a PDB file."""
    with open(path) as fh:
        for line in fh:
            if line.startswith("ATOM"):
                yield line.split()


def count_atoms(path):
    """Return the total number of atoms in the file"""
    return sum(1 for f in atom_records(path))
    
def count_chains(path):
    """Return the number of disctinct chains"""
    return len({f[4] for f in atom_records(path)})
    

def count_residues(path):
    """Return the number of disctinct residue chain IDs"""
    return len({(f[4], f[5]) for f in atom_records(path)})


def count_names(path):
    """Return the unique names for each residue"""
    return {f[3] for f in atom_records(path)}
    

