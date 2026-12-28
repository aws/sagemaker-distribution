#!/bin/bash
jupyter_scheduler_version=$(micromamba list | awk '$1=="jupyter-scheduler" {print $2}')
# dash registers a pytest plugin that creates an ipykernel Comm on import; its DeprecationWarning becomes an error
# under the project's filterwarnings=error and pytest fails to start.
# The tests leave sqlite connections open; the resulting PytestUnraisableExceptionWarning also becomes an error.
export PYTEST_ADDOPTS="-p no:dash -W ignore::pytest.PytestUnraisableExceptionWarning"

git checkout tags/v$jupyter_scheduler_version || exit 1


pip install ".[test]"

test_files=(
    "jupyter_scheduler/tests/test_execution_manager.py"
    "jupyter_scheduler/tests/test_handlers.py"
    "jupyter_scheduler/tests/test_job_files_manager.py"
    "jupyter_scheduler/tests/test_orm.py"
    "jupyter_scheduler/tests/test_scheduler.py"
)

for test_file in "${test_files[@]}"; do
    echo "Running tests in $test_file"
    pytest -v "$test_file" || exit $?
done