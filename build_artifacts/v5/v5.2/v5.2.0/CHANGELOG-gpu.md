# Change log: 5.2.0 (gpu)

This page lists all package changes since the previous release (5.1.1).

## Direct dependencies

> [!NOTE]
> These packages are explicitly included in the image. Their updates follow SageMaker Distribution's [versioning strategy](https://github.com/aws/sagemaker-distribution#versioning-strategy).

### Changed

Package | Previous Version | Current Version | Change Type
---|---|---|---
strands-agents|0.3.0|1.69.0|major
altair|6.3.0|6.4.0|minor
pip|26.2.2|26.3.1|minor
uvicorn|0.54.0|0.56.0|minor
fastapi|0.165.0|0.166.0|minor
langchain-aws|1.9.3|1.10.2|minor
sagemaker-mlflow|0.5.0|0.7.0|minor
strands-agents-mcp-server|0.1.2|0.4.0|minor
strands-agents-tools|0.1.9|0.9.0|minor
amazon_sagemaker_sql_editor|1.0.0|1.0.1|patch
langchain|1.5.2|1.5.3|patch
langchain-openai|1.8.5|1.8.8|patch
sagemaker-code-editor|1.10.5|1.10.8|patch
sagemaker-studio-dataengineering-sessions|1.3.29|1.3.30|patch
uv|0.13.9|0.13.10|patch

## Indirect dependencies

> [!NOTE]
> These packages are pulled in automatically to satisfy the requirements of the direct dependencies. Their versions may vary between releases.

### Changed

Package | Previous Version | Current Version | Change Type
---|---|---|---
filelock|3.32.6|4.4.2|major
rdma-core|65.0|66.0|major
pillow|11.3.0|13.0.0|major
libpq|18.7|19.0|major
smart_open|9.0.6|10.0.3|major
python-xxhash|3.7.0|4.1.0|major
graphviz|14.1.2|12.0.0|major
smart-open|9.0.6|10.0.3|major
libexpat|2.9.0|2.11.0|minor
ca-certificates|2026.10.23|2026.11.20|minor
idna|3.20|3.21|minor
certifi|2026.10.23|2026.11.20|minor
httpx|0.28.1|0.29.0|minor
packaging|26.3|26.4|minor
mkl|2026.1.0|2026.2.1|minor
libcublas|13.10.0.20|13.11.0.59|minor
libcudnn|9.28.1.4|9.29.0.40|minor
narwhals|2.29.0|2.31.0|minor
async-lru|2.4.0|2.5.0|minor
argon2-cffi-bindings|26.1.0|26.2.0|minor
terminado|0.18.1|0.19.0|minor
nbconvert-core|7.17.2|7.18.0|minor
nbconvert-pandoc|7.17.2|7.18.0|minor
nbconvert|7.17.2|7.18.0|minor
babel|2.18.0|2.19.0|minor
jupyterlab_server|2.28.1|2.29.0|minor
lxml|6.1.3|6.2.1|minor
pyopenssl|26.4.0|26.5.1|minor
fonttools|4.68.0|4.69.1|minor
libfreetype6|2.14.3|2.15.0|minor
libfreetype|2.14.3|2.15.0|minor
freetype|2.14.3|2.15.0|minor
libcups|2.3.3|2.4.21|minor
google-auth|2.62.2|2.63.4|minor
opentelemetry-api|1.45.2|1.46.1|minor
google-api-core|2.44.0|2.46.0|minor
opentelemetry-sdk|1.45.2|1.46.1|minor
opentelemetry-proto|1.45.1|1.46.1|minor
virtualenv|21.15.9|21.17.2|minor
regex|2026.11.19|2026.12.8|minor
fastcore|2.2.45|2.3.19|minor
python-fasthtml|0.14.26|0.15.2|minor
bcrypt|5.0.0|5.1.0|minor
mypy_extensions|1.1.0|1.2.0|minor
simdjson|5.1.1|5.3.0|minor
coverage|7.17.4|7.18.0|minor
libcudnn-dev|9.28.1.4|9.29.0.40|minor
cudnn|9.28.1.4|9.29.0.40|minor
cyclopts|5.5.2|5.7.3|minor
databricks-sdk|0.169.0|0.174.0|minor
uvloop|0.22.1|0.23.0|minor
uvicorn-standard|0.54.0|0.56.0|minor
fastapi-core|0.165.0|0.166.0|minor
opentelemetry-exporter-otlp-proto-common|1.45.1|1.46.1|minor
opentelemetry-exporter-otlp-proto-http|1.45.1|1.46.1|minor
uncalled-for|0.4.0|0.6.4|minor
freetds|1.5.22|1.6|minor
google-api-core-grpc|2.44.0|2.46.0|minor
google-cloud-core|2.8.0|2.9.0|minor
ml_dtypes|0.6.0|0.7.0|minor
langsmith|0.15.1|0.16.10|minor
langchain-core|1.8.4|1.9.3|minor
param|2.4.2|2.5.0|minor
panel-core|1.10.0|1.11.2|minor
panel-material-ui|0.16.6|0.17.0|minor
panel|1.10.0|1.11.2|minor
snowballstemmer|3.1.1|3.2.1|minor
pytoolconfig|1.3.1|1.4.0|minor
rope|1.15.2|1.16.0|minor
sagemaker-core|2.30.0|2.32.0|minor
sagemaker-train|1.30.0|1.31.0|minor
sagemaker-serve|1.30.0|1.31.0|minor
sqlalchemy-bigquery|1.17.3|1.19.0|minor
sqlglot|30.33.0|30.40.0|minor
slack-sdk|3.48.0|3.50.0|minor
slack-bolt|1.30.0|1.31.1|minor
llvm-openmp|23.1.6|23.1.7|patch
liblzma|5.8.3|5.8.5|patch
hf-xet|1.8.0|1.8.2|patch
yaml|0.2.5|0.2.7|patch
charset-normalizer|3.5.2|3.5.3|patch
typer|0.29.2|0.29.3|patch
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
nccl|2.32.6.1|2.32.7.1|patch
cuda-nvdisasm|13.5.37|13.5.76|patch
cuda-cuobjdump|13.5.37|13.5.76|patch
cuda-crt-tools|13.5.37|13.5.79|patch
cuda-nvvm-tools|13.5.37|13.5.79|patch
cuda-nvcc-tools|13.5.37|13.5.79|patch
krb5|1.22.2|1.22.3|patch
platformdirs|4.14.8|4.14.10|patch
tornado|6.6.1|6.6.2|patch
soupsieve|4.1.3|4.1.4|patch
jupyter_server|2.21.1|2.21.2|patch
decorator|5.3.1|5.3.2|patch
parso|0.8.7|0.8.8|patch
jedi|0.20.1|0.20.2|patch
wcwidth|0.9.4|0.9.6|patch
tomlkit|0.15.2|0.15.3|patch
snowflake-connector-python|4.8.0|4.8.1|patch
libglib|2.90.1|2.90.2|patch
authlib|1.9.9|1.9.11|patch
libvulkan-loader|1.4.357.0|1.4.363.0|patch
libdrm|2.4.129|2.4.134|patch
libxkbcommon|1.13.2|1.13.3|patch
qt6-main|6.12.0|6.12.1|patch
pyside6|6.12.0|6.12.1|patch
python-discovery|1.9.6|1.9.11|patch
python-slugify|9.2.0|9.2.1|patch
markdown|3.11.3|3.11.4|patch
pdf2image|1.17.0|1.17.1|patch
tifffile|2026.11.16|2026.11.26|patch
libnvjpeg|13.3.2.43|13.3.3.94|patch
fastdownload|0.0.8|0.0.9|patch
preshed|3.0.13|3.0.16|patch
backports.zstd|1.8.0|1.8.1|patch
bokeh|3.10.0|3.10.2|patch
cachebox|6.2.11|6.2.12|patch
pydantic-settings|2.16.3|2.16.4|patch
sse-starlette|3.7.0|3.7.1|patch
gds-tools|1.20.0.107|1.20.1.14|patch
google-crc32c|1.9.0|1.9.1|patch
google-cloud-bigquery-core|3.47.0|3.47.1|patch
ormsgpack|1.13.0|1.13.1|patch
langgraph-sdk|0.4.14|0.4.15|patch
langgraph|1.2.24|1.2.25|patch
mmh3|5.3.1|5.3.2|patch
psycopg2|2.9.12|2.9.13|patch
psycopg2-binary|2.9.12|2.9.13|patch
pymssql|2.4.6|2.4.7|patch
opentelemetry-semantic-conventions|0.66b2|0.67b1|
opentelemetry-exporter-prometheus|0.66b2|0.67b1|
opentelemetry-exporter-http-transport|0.66b1|0.67b1|
opentelemetry-exporter-otlp-common|0.66b1|0.67b1|
opentelemetry-instrumentation|0.66b2|0.67b1|
opentelemetry-instrumentation-threading|0.66b2|0.67b1|

### New

Package | Version
---|---
turbohtml|1.16.5
zlib-ng|2.3.3
gtk2|2.24.33
libstdcxx-ng|16.2.0
markdownify|1.2.4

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
glib-tools|2.90.1
xorg-libxinerama|1.1.6
gtk3|3.24.52
