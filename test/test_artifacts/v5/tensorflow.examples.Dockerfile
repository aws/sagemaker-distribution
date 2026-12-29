ARG SAGEMAKER_DISTRIBUTION_IMAGE
FROM $SAGEMAKER_DISTRIBUTION_IMAGE

ARG MAMBA_DOCKERFILE_ACTIVATE=1
RUN sudo apt-get update && \
    sudo apt-get install -y git && \
    git clone --recursive https://github.com/tensorflow/docs.git && \
    :

# v5 images default Keras to the PyTorch backend; the TensorFlow guides use Keras with TensorFlow tensors.
ENV KERAS_BACKEND=tensorflow

WORKDIR "docs/site/en/guide"
COPY --chown=$MAMBA_USER:$MAMBA_USER tensorflow ./
RUN chmod +x run_tensorflow_example_notebooks.sh

RUN micromamba install -y --freeze-installed -c conda-forge papermill

CMD ["./run_tensorflow_example_notebooks.sh"]
