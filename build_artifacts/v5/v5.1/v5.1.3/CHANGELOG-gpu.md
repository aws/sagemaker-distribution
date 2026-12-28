# Change log: 5.1.3 (gpu)

This page lists all package changes since the previous release (5.1.2).

## Direct dependencies

> [!NOTE]
> These packages are explicitly included in the image. Their updates follow SageMaker Distribution's [versioning strategy](https://github.com/aws/sagemaker-distribution#versioning-strategy).

### Changed

Package | Previous Version | Current Version | Change Type
---|---|---|---
amazon-sagemaker-sql-magic|0.2.0|0.2.1|patch
amazon_sagemaker_sql_editor|1.0.0|1.0.2|patch
fastapi|0.165.0|0.165.2|patch
langchain|1.5.2|1.5.3|patch
langchain-openai|1.8.5|1.8.11|patch
sagemaker-code-editor|1.10.5|1.10.9|patch
sagemaker-studio-dataengineering-sessions|1.3.29|1.3.30|patch

## Indirect dependencies

> [!NOTE]
> These packages are pulled in automatically to satisfy the requirements of the direct dependencies. Their versions may vary between releases.

### Changed

Package | Previous Version | Current Version | Change Type
---|---|---|---
caio|0.12.10|1.0.1|major
webcolors|25.10.0|26.12.1|major
cryptography|50.0.2|51.0.1|major
libpq|18.7|19.0|major
python-slugify|9.2.0|10.0.1|major
gdown|6.5.2|7.0.1|major
graphviz|14.1.2|12.0.0|major
thinc|8.3.13|10.0.0|major
interface_meta|1.3.0|2.0.1|major
cachetools|7.3.0|8.0.5|major
conda-index|0.13.0|26.12.0|major
conda-pypi|0.13.0|26.12.0|major
sse-starlette|3.7.1|5.0.0|major
gunicorn|26.2.0|27.0.1|major
uuid-utils|0.17.0|1.3.0|major
python-flatbuffers|25.12.19|26.12.11|major
opensearch-py|2.5.0|3.2.0|major
oracledb|3.4.2|26.2.0|major
filelock|4.3.2|4.7.0|minor
idna|3.20|3.22|minor
hyperframe|6.1.0|6.2.1|minor
annotated-types|0.8.0|0.9.0|minor
markdown-it-py|4.3.0|4.4.0|minor
typer|0.29.3|0.30.1|minor
mkl|2026.2.1|2026.3.0|minor
libcublas|13.10.0.20|13.11.0.59|minor
libcudnn|9.28.1.4|9.29.0.40|minor
onednn|3.14.2|3.15|minor
libnghttp2|1.71.0|1.72.0|minor
multidict|7.2.1|7.3.0|minor
aiofile|3.12.3|3.14.0|minor
narwhals|2.30.0|2.31.0|minor
async-lru|2.4.0|2.5.0|minor
platformdirs|4.14.9|4.16.0|minor
terminado|0.18.1|0.19.0|minor
nbconvert-core|7.17.2|7.18.0|minor
prometheus_client|0.26.0|0.27.0|minor
pandoc|3.14|3.15|minor
nbconvert-pandoc|7.17.2|7.18.0|minor
nbconvert|7.17.2|7.18.0|minor
jupyterlab_server|2.28.1|2.29.0|minor
pyopenssl|26.4.0|26.5.1|minor
sqlparse|0.5.0|0.6.1|minor
authlib|1.9.10|1.10.0|minor
libfreetype6|2.14.3|2.15.0|minor
libfreetype|2.14.3|2.15.0|minor
freetype|2.14.3|2.15.0|minor
fontconfig|2.18.4|2.19.0|minor
libcups|2.3.3|2.4.21|minor
libxcrypt|4.4.38|4.5.2|minor
opentelemetry-api|1.45.2|1.46.1|minor
google-api-core|2.44.0|2.46.2|minor
opentelemetry-sdk|1.45.2|1.46.1|minor
opentelemetry-proto|1.45.1|1.46.1|minor
smart_open|10.0.1|10.1.0|minor
virtualenv|21.15.14|21.19.0|minor
regex|2026.11.30|2026.12.31|minor
imageio|2.38.2|2.39.0|minor
tifffile|2026.11.26|2026.12.12|minor
starlette|1.10.0|1.11.2|minor
uvloop|0.23.0|0.24.0|minor
plum-dispatch|2.10.1|2.11.0|minor
smart-open|10.0.1|10.1.0|minor
weasel|1.0.1|1.1.0|minor
awswrangler|3.18.0|3.19.0|minor
bcrypt|5.0.0|5.1.0|minor
black|26.10.1|26.12.0|minor
conda-libmamba-solver|26.10.1|26.12.0|minor
py-rattler|0.28.1|0.30.2|minor
conda-rattler-solver|26.11.0|26.12.0|minor
libcudnn-dev|9.28.1.4|9.29.0.40|minor
cudnn|9.28.1.4|9.29.0.40|minor
cyclopts|5.5.3|5.10.0|minor
databricks-sdk|0.171.0|0.180.0|minor
deepdiff|9.2.1|9.3.0|minor
deltalake|1.6.6|1.7.0|minor
opentelemetry-exporter-otlp-proto-common|1.45.1|1.46.1|minor
opentelemetry-exporter-otlp-proto-http|1.45.1|1.46.1|minor
griffelib|2.4.1|2.5.0|minor
uncalled-for|0.6.3|0.7.0|minor
google-api-core-grpc|2.44.0|2.46.2|minor
google-cloud-core|2.8.0|2.9.2|minor
jiter|0.19.0|0.21.0|minor
jsonpatch|1.48|1.49|minor
ml_dtypes|0.6.0|0.7.0|minor
langsmith|0.16.4|0.18.3|minor
langchain-core|1.8.5|1.9.7|minor
langgraph-checkpoint|4.3.2|4.4.2|minor
mdit-py-plugins|0.7.0|0.8.0|minor
mlflow-skinny|3.18.0|3.19.0|minor
mlflow-ui|3.18.0|3.19.0|minor
mlflow|3.18.0|3.19.0|minor
param|2.5.0|2.6.0|minor
panel-core|1.11.2|1.12.0|minor
panel-material-ui|0.17.0|0.18.0|minor
panel|1.11.2|1.12.0|minor
snowballstemmer|3.1.1|3.2.1|minor
pymssql|2.4.6|2.5.0|minor
sagemaker-core|2.31.0|2.32.0|minor
sagemaker-train|1.31.0|1.32.0|minor
sagemaker-serve|1.31.0|1.32.0|minor
sqlalchemy-bigquery|1.17.3|1.19.0|minor
sqlglot|30.35.0|30.41.0|minor
trino-python-client|0.340.0|0.341.0|minor
slack-sdk|3.48.0|3.53.0|minor
slack-bolt|1.30.0|1.31.2|minor
termcolor|3.3.0|3.4.0|minor
llvm-openmp|23.1.6|23.1.7|patch
liblzma|5.8.3|5.8.5|patch
hf-xet|1.8.0|1.8.2|patch
pyyaml|6.0.3|6.0.5|patch
tqdm|4.70.1|4.70.2|patch
pygments|2.21.0|2.21.1|patch
cuda-cudart_linux-64|13.5.37|13.5.76|patch
cuda-cudart|13.5.37|13.5.76|patch
cuda-cupti|13.5.25|13.5.76|patch
cuda-nvrtc|13.5.37|13.5.79|patch
cuda-nvtx|13.5.25|13.5.76|patch
libcufft|12.5.0.14|12.5.0.65|patch
libcufile|1.20.0.107|1.20.1.14|patch
libcurand|10.4.5.25|10.4.5.76|patch
libnvjitlink|13.5.37|13.5.79|patch
libcusparse|12.9.4.2|12.9.8.2|patch
libcusolver|12.4.1.2|12.4.2.4|patch
cuda-nvdisasm|13.5.37|13.5.76|patch
cuda-cuobjdump|13.5.37|13.5.76|patch
cuda-crt-tools|13.5.37|13.5.79|patch
cuda-nvvm-tools|13.5.37|13.5.79|patch
cuda-nvcc-tools|13.5.37|13.5.79|patch
krb5|1.22.2|1.22.5|patch
tornado|6.6.1|6.6.2|patch
soupsieve|4.1.3|4.1.6|patch
jupyter_server|2.21.1|2.21.3|patch
debugpy|1.8.22|1.8.23|patch
parso|0.8.7|0.8.8|patch
jedi|0.20.1|0.20.2|patch
wcwidth|0.9.5|0.9.6|patch
s3transfer|0.19.3|0.19.5|patch
tomlkit|0.15.2|0.15.3|patch
diskcache|5.6.3|5.6.4|patch
archspec|0.2.6|0.2.9|patch
libglib|2.90.2|2.90.3|patch
libjpeg-turbo|3.2.1|3.2.2|patch
pyparsing|3.3.3|3.3.4|patch
libglvnd|1.7.0|1.7.1|patch
libegl|1.7.0|1.7.1|patch
libglx|1.7.0|1.7.1|patch
libgl|1.7.0|1.7.1|patch
libopengl|1.7.0|1.7.1|patch
libvulkan-loader|1.4.363.0|1.4.370.0|patch
libdrm|2.4.129|2.4.134|patch
libglx-devel|1.7.0|1.7.1|patch
libgl-devel|1.7.0|1.7.1|patch
libegl-devel|1.7.0|1.7.1|patch
libxkbcommon|1.13.2|1.13.3|patch
xorg-libxdamage|1.1.6|1.1.7|patch
qt6-main|6.12.0|6.12.1|patch
pyside6|6.12.0|6.12.1|patch
google-auth|2.63.1|2.63.7|patch
distlib|0.4.4|0.4.5|patch
python-discovery|1.9.9|1.9.16|patch
xorg-libxscrnsaver|1.2.4|1.2.5|patch
libnvjpeg|13.3.2.43|13.3.3.94|patch
fastcore|2.3.12|2.3.46|patch
python-multipart|0.0.34|0.0.37|patch
python-dotenv|1.2.4|1.2.5|patch
python-fasthtml|0.15.1|0.15.14|patch
fastdownload|0.0.8|0.0.11|patch
cymem|2.0.13|2.0.16|patch
preshed|3.0.13|3.0.16|patch
cython-blis|1.3.3|1.3.4|patch
spacy|3.8.16|3.8.21|patch
libsolv|0.7.41|0.7.42|patch
frozendict|2.5.0|2.5.1|patch
coverage|7.18.0|7.18.1|patch
fastapi-cli|0.0.32|0.0.35|patch
fastapi-core|0.165.0|0.165.2|patch
pydantic-settings|2.16.3|2.16.4|patch
libnuma|2.0.18|2.0.19|patch
gds-tools|1.20.0.107|1.20.1.14|patch
google-crc32c|1.9.0|1.9.1|patch
google-resumable-media|2.11.0|2.11.1|patch
google-cloud-bigquery-core|3.47.0|3.47.2|patch
huey|3.5.4|3.5.6|patch
jupyter-ai-router|0.1.1|0.1.2|patch
langgraph-sdk|0.4.14|0.4.17|patch
linkify-it-py|2.2.0|2.2.3|patch
mmh3|5.3.1|5.3.2|patch
psycopg2|2.9.12|2.9.13|patch
psycopg2-binary|2.9.12|2.9.13|patch
libsystemd0|262.2|263|
libudev1|262.2|263|
opentelemetry-semantic-conventions|0.66b2|0.67b1|
opentelemetry-exporter-prometheus|0.66b2|0.67b1|
opentelemetry-exporter-http-transport|0.66b1|0.67b1|
opentelemetry-exporter-otlp-common|0.66b1|0.67b1|
opentelemetry-instrumentation|0.66b2|0.67b1|
opentelemetry-instrumentation-threading|0.66b2|0.67b1|

### New

Package | Version
---|---
turbohtml|1.18.2
gtk2|2.24.33
libstdcxx-ng|16.2.0
meteorjson|3.13.0
events|0.5
opensearch-protobufs|1.7.0

### Removed

Package | Last Version
---|---
hicolor-icon-theme|0.17
adwaita-icon-theme|51.0
webencodings|0.6.1
bleach|6.4.0
tinycss2|1.4.0
bleach-with-css|6.4.0
at-spi2-core|2.40.3
at-spi2-atk|2.38.0
epoxy|1.5.10
glib-tools|2.90.2
xorg-libxinerama|1.1.6
gtk3|3.24.52
cachebox|6.2.11
