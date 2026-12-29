#!/bin/bash
pip install pytest
SITE_PACKAGES=$(pip show sagemaker-studio | grep Location | awk '{print $2}')
# The UDF tests and the EMR interceptor token-refresh tests import pyspark, which v5 images do not ship.
pytest -vv -r p $SITE_PACKAGES/sagemaker_studio \
    --ignore $SITE_PACKAGES/sagemaker_studio/_test/unit/utils/udf \
    -k "not test_resource_not_found_raises_grpc_exception" || exit $?
