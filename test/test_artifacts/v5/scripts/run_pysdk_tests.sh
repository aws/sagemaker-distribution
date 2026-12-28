#!/bin/bash

# The Dockerfile sets AWS_DEFAULT_REGION=us-east-1, which the SDK's unit tests require.

# We need to checkout the version of sagemaker-python-sdk that is installed in the mamba environment.
core_version=$(micromamba list | awk '$1=="sagemaker-core" {print $2}')

# sagemaker-core is released on its own version, so find the SDK tag that ships the installed sagemaker-core.
tag=""
for t in $(git tag -l 'v3.*' --sort=-v:refname); do
    if [ "$(git show "$t:sagemaker-core/VERSION" 2>/dev/null)" = "$core_version" ]; then
        tag=$t
        break
    fi
done
if [ -z "$tag" ]; then
    echo "No sagemaker-python-sdk tag ships sagemaker-core $core_version"
    exit 1
fi
echo "Testing sagemaker-core $core_version at $tag"
git checkout "$tag" || exit $?

# SDK v3 is a monorepo (sagemaker-core, -train, -serve, -mlops). The installed sub-packages are released on their
# own versions, so only sagemaker-core's unit tests reliably match the installed code at the v3 tag.
# tests/unit/local needs a local Docker/SageMaker-local setup; test_version.py reads a VERSION file from the source tree.
cd sagemaker-core
pytest tests/unit -n auto -p no:cacheprovider \
    --ignore tests/unit/local \
    --ignore tests/unit/modules/local_core \
    --ignore tests/unit/test_version.py || exit $?
