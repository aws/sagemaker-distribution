#!/bin/bash
set -e
# dash registers a pytest plugin that creates an ipykernel Comm on import; its DeprecationWarning becomes an error
# under the project's filterwarnings=error and pytest fails to start.
export PYTEST_ADDOPTS="-p no:dash"

uvicorn_version=$(micromamba list | awk '$1=="uvicorn" {print $2}')

# Uvicorn release tags have no "v" prefix.
git checkout tags/$uvicorn_version

# Test dependencies live in the "dev" dependency group of pyproject.toml (includes pytest-xdist, required by addopts).
pip install --group dev

# --import-mode=importlib keeps pytest from putting the source tree first on sys.path; the source tree has no generated
# uvicorn/_version.py, so the installed package must be the one imported.
# The multiprocess supervisor tests send signals to worker processes, which do not behave the same inside a test container.
pytest tests -v --import-mode=importlib -k "not test_main.py" --ignore tests/supervisors/test_multiprocess.py
