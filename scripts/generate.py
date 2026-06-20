"""
Generator CLI for the PyCore data-driven dispatch tables.

This script replaces the previous behaviour where importing the package
had the side effect of writing generated files to disk. Now you must
invoke this script explicitly whenever the declarative interface in
``Interfaces/interfaces.py`` changes.

Usage:
    python scripts/generate.py

Outputs:
    - Service/General/Utils/import_services.py (auto-generated wildcard
      imports for every entity service module)

The generated ``import_services.py`` is committed to the repository so
that no generation step is required at runtime. Regenerate it whenever
you add, remove or rename an entity in ``Interfaces/interfaces.py``.
"""

from __future__ import annotations

import os
import sys

# Make the project root importable regardless of where the script is
# invoked from.
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
sys.path.insert(0, _ROOT)

from modules.Builders.dictServiceGenerator import (  # noqa: E402
    create_import_file,
    generate_services_dict,
)


def main() -> int:
    services = generate_services_dict()
    print(f"Discovered {len(services)} entities in Interfaces/interfaces.py:")
    for class_name, module_path in sorted(services.items()):
        print(f"  - {class_name}  ->  {module_path}")

    create_import_file()
    print()
    print("Done. The generated import file has been written.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())