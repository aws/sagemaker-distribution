#!/bin/bash
# v5 images ship TensorFlow but not JAX; the image sets KERAS_BACKEND=torch, and the *_tensorflow guides set their own backend.
keras_version=$(micromamba list | awk '$1=="keras" {print $2}')

git checkout tags/v$keras_version || exit $?
# guides/ only exists at release tags, so enter it after the checkout.
cd guides || exit $?
# Ref: https://keras.io/guides/, https://github.com/keras-team/keras-io/tree/master
for file in *.py; do
    case "$file" in
        *_in_jax.py | *_with_jax.py)
            # JAX is not installed in v5 images.
            continue ;;
        transfer_learning.py)
            # 20 epochs, takes a very long time to execute
            # https://github.com/keras-team/keras-io/blob/master/guides/transfer_learning.py#L562
            continue ;;
        distributed_training_with_torch.py)
            # Cannot re-initialize CUDA in forked subprocess. To use CUDA with multiprocessing, you must use the 'spawn' start method
            continue ;;
        custom_train_step_in_torch.py)
            # AttributeError: 'list' object has no attribute 'shape'
            continue ;;
        writing_a_custom_training_loop_in_torch.py)
            # Expected all tensors to be on the same device, but found at least two devices, cuda:0 and cpu!
            continue ;;
    esac
    echo "Running $file"
    python "$file" || exit $?
done
