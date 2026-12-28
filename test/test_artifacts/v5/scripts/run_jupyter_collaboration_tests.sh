#!/bin/bash
set -e
# dash registers a pytest plugin that creates an ipykernel Comm on import; its DeprecationWarning becomes an error
# under the project's filterwarnings=error and pytest fails to start.
# Newer pytest-asyncio warns when asyncio_default_fixture_loop_scope is unset, which filterwarnings=error turns into a failure.
export PYTEST_ADDOPTS="-p no:dash -o asyncio_default_fixture_loop_scope=function"

jupyter_collaboration_version=$(micromamba list | awk '$1=="jupyter-collaboration" {print $2}')

git checkout tags/v$jupyter_collaboration_version

# Test the installed packages. `pip install ".[test]"` rebuilds the JS extensions from source, which needs a
# jupyterlab inside pip's isolated build env and fails. Install only the test dependencies of jupyter-server-ydoc.
micromamba install --freeze-installed -y -c conda-forge pytest pytest-asyncio pytest-jupyter pytest-timeout dirty-equals httpx-ws

pytest tests/ -v
