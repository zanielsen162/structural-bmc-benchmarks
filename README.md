# Structural BMC Benchmarks

A local Python library for studying structural parameters of bounded model checking formulas.
The AIGER primitives derive from the CSE 216 planted-instance project by Z. Nielsen and A. Pearson.
The Python unroller reproduces the clause ordering of simpleCAR revision be608d0 for these models.

Run the standard-library tests with `PYTHONPATH=src python3 -m unittest discover -s tests`.
