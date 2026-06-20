"""Pytest configuration and fixtures.

The tests in this repository are intentionally limited to the
data-shaping layers of the engine (const.py, Collections.py,
Interfaces/interfaces.py, dental_agent error path). The MongoController
and the Flask routes depend on a live MongoDB instance and on the
service modules in ``Service/General/Utils/`` that are not present in
this project yet; those are deliberately left for a follow-up patch
once the import paths and missing helpers are resolved.
"""
import os
import sys

import pytest

# Ensure the project root is importable from any test file regardless of
# the working directory pytest was invoked from.
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)