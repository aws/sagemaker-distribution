ARG SAGEMAKER_DISTRIBUTION_IMAGE
FROM $SAGEMAKER_DISTRIBUTION_IMAGE

ARG MAMBA_DOCKERFILE_ACTIVATE=1
RUN git clone --recursive https://github.com/pytorch/examples

# During automation some tests fails with `libcuda.so: cannot open shared object file: No such file or directory`
# But libcuda.so.1 exists. Adding this resolves, but also adding `2>/dev/null` to ignore if not needed.
RUN sudo ln -s /usr/lib/x86_64-linux-gnu/libcuda.so.1 /usr/lib/x86_64-linux-gnu/libcuda.so 2>/dev/null

RUN micromamba install --freeze-installed -y conda-forge::uv

# uv ignores the conda "base" environment, so point `uv pip`/`uv run` at the image's python explicitly.
ENV UV_SYSTEM_PYTHON=1

WORKDIR "examples"

# The script reads the example list from its first argument (utils.sh), not from an EXAMPLES env var.
# Same list as run_all() minus mnist_hogwild (pins torchvision==0.20.0), time_sequence_prediction (pins torch<2.6),
# siamese_network (calls np.array(copy=None), which needs numpy 2; v4 images ship numpy 1.26),
# and gcn/gat (they download the Cora dataset from linqs-data.soe.ucsc.edu, whose TLS certificate fails to verify).
# Shell form on purpose: the script derives its directory from $0, which breaks when exec form passes an absolute path.
CMD ./run_python_examples.sh "dcgan,fast_neural_style,imagenet,mnist,mnist_forward_forward,mnist_rnn,regression,reinforcement_learning,vae,word_language_model,fx"
