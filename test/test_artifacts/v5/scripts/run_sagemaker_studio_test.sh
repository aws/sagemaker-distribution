#!/bin/bash
pip install pytest
SITE_PACKAGES=$(pip show sagemaker-studio | grep Location | awk '{print $2}')
# Run from site-packages so pytest node IDs are relative paths that --deselect can match.
cd "$SITE_PACKAGES" || exit $?
TESTS=sagemaker_studio/_test/unit/utils
# These tests import pyspark, which v5 images do not ship:
# - every test under udf/
# - TestDoRefreshToken::test_resource_not_found_raises_grpc_exception in the EMR on EC2 and EMR on EKS interceptor tests
pytest -vv -r p -p no:cacheprovider sagemaker_studio \
    --ignore $TESTS/udf \
    --deselect $TESTS/spark/session/emr_ec2/test_emr_ec2_interceptors.py::TestDoRefreshToken::test_resource_not_found_raises_grpc_exception \
    --deselect $TESTS/spark/session/emr_eks/test_emr_eks_interceptors.py::TestDoRefreshToken::test_resource_not_found_raises_grpc_exception || exit $?
