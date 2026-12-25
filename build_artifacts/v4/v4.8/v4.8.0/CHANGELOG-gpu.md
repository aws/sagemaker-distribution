# Change log: 4.8.0 (gpu)

This page lists all package changes since the previous release (4.7.1).

## Direct dependencies

> [!NOTE]
> These packages are explicitly included in the image. Their updates follow SageMaker Distribution's [versioning strategy](https://github.com/aws/sagemaker-distribution#versioning-strategy).

### Changed

Package | Previous Version | Current Version | Change Type
---|---|---|---
altair|6.3.0|6.4.0|minor
pip|26.2.2|26.3.1|minor
uvicorn|0.54.0|0.58.0|minor
fastapi|0.162.0|0.168.4|minor
mlflow|3.17.2|3.19.0|minor
sagemaker-mlflow|0.5.0|0.7.0|minor
sagemaker-python-sdk|3.26.0|3.29.0|minor
strands-agents-mcp-server|0.1.2|0.4.0|minor
amazon-sagemaker-sql-magic|0.2.0|0.2.1|patch
amazon_sagemaker_sql_editor|0.2.8|0.2.9|patch
jupyter-server-proxy|4.6.0|4.6.1|patch
sagemaker-code-editor|1.10.3|1.10.5|patch
sagemaker-studio-dataengineering-extensions|1.3.15|1.3.16|patch
sagemaker-studio-dataengineering-sessions|1.3.27|1.3.30|patch
uv|0.13.7|0.13.10|patch

## Indirect dependencies

> [!NOTE]
> These packages are pulled in automatically to satisfy the requirements of the direct dependencies. Their versions may vary between releases.

### Changed

Package | Previous Version | Current Version | Change Type
---|---|---|---
filelock|3.32.6|4.7.0|major
rdma-core|65.0|66.0|major
caio|0.12.10|1.0.0|major
cryptography|50.0.2|51.0.1|major
smart_open|9.0.2|10.0.6|major
python-xxhash|3.7.0|4.1.0|major
gdown|6.5.1|7.0.1|major
thinc|8.3.13|10.0.0|major
smart-open|9.0.2|10.0.6|major
interface_meta|1.3.0|2.0.1|major
cachetools|7.2.8|8.0.5|major
conda-index|0.13.0|26.12.0|major
conda-pypi|0.13.0|26.12.0|major
sse-starlette|3.6.0|4.0.1|major
gunicorn|26.2.0|27.0.1|major
uuid-utils|0.17.0|1.3.0|major
python-flatbuffers|25.12.19|26.12.11|major
opensearch-py|2.5.0|3.2.0|major
oracledb|3.4.2|26.2.0|major
libexpat|2.9.0|2.11.0|minor
libxcrypt|4.4.38|4.5.2|minor
ca-certificates|2026.10.23|2026.11.20|minor
openssl|3.6.5|3.5.10|minor
certifi|2026.10.23|2026.11.20|minor
idna|3.20|3.22|minor
accelerate|1.15.0|1.16.0|minor
libnghttp2|1.71.0|1.72.0|minor
libfreetype6|2.14.3|2.15.0|minor
libfreetype|2.14.3|2.15.0|minor
freetype|2.14.3|2.15.0|minor
multidict|7.2.1|7.3.0|minor
aiofile|3.12.3|3.14.0|minor
narwhals|2.28.0|2.31.0|minor
async-lru|2.4.0|2.5.0|minor
argon2-cffi-bindings|26.1.0|26.2.0|minor
platformdirs|4.14.5|4.16.0|minor
tornado|6.5.10|6.6.2|minor
jsonpointer|3.8|3.12|minor
terminado|0.18.1|0.19.0|minor
soupsieve|4.0|4.1.6|minor
nbconvert-core|7.17.2|7.18.0|minor
prometheus_client|0.26.0|0.27.0|minor
send2trash|2.1.0|2.2.0|minor
pandoc|3.13|3.15|minor
nbconvert-pandoc|7.17.2|7.18.0|minor
nbconvert|7.17.2|7.18.0|minor
hyperframe|6.1.0|6.2.1|minor
httpx|0.28.1|0.29.0|minor
babel|2.18.0|2.19.0|minor
jupyterlab_server|2.28.1|2.29.0|minor
pyopenssl|26.4.0|26.5.1|minor
sqlparse|0.5.0|0.6.1|minor
expat|2.9.0|2.11.0|minor
authlib|1.9.3|1.10.0|minor
fonttools|4.68.0|4.69.1|minor
google-auth|2.62.1|2.63.7|minor
google-api-core|2.29.0|2.33.0|minor
opentelemetry-api|1.45.1|1.46.1|minor
opentelemetry-sdk|1.45.1|1.46.1|minor
opentelemetry-proto|1.45.1|1.46.1|minor
threadpoolctl|3.7.0|3.8.0|minor
python-slugify|9.1.3|9.2.1|minor
markdown-it-py|4.2.0|4.4.0|minor
regex|2026.9.29|2026.12.23|minor
nspr|4.40|4.41|minor
imageio|2.38.1|2.39.0|minor
fastcore|2.2.37|2.3.36|minor
starlette|1.10.0|1.11.2|minor
uvloop|0.22.1|0.24.0|minor
uvicorn-standard|0.54.0|0.58.0|minor
python-fasthtml|0.14.18|0.15.11|minor
plum-dispatch|2.10.1|2.11.0|minor
ujson|6.0.0|6.1.0|minor
typer|0.27.3|0.29.5|minor
weasel|1.0.1|1.1.0|minor
optuna|5.0.0|5.1.0|minor
awswrangler|3.18.0|3.19.0|minor
bcrypt|5.0.0|5.1.0|minor
mypy_extensions|1.1.0|1.2.0|minor
black|26.10.1|26.12.0|minor
conda-libmamba-solver|26.10.1|26.12.0|minor
py-rattler|0.28.1|0.30.2|minor
conda-rattler-solver|26.10.2|26.12.0|minor
coverage|7.17.0|7.18.0|minor
cyclopts|5.3.3|5.10.0|minor
databricks-sdk|0.161.0|0.180.0|minor
deepdiff|9.1.0|9.3.0|minor
deltalake|1.6.6|1.7.0|minor
email-validator|2.3.0|2.4.0|minor
email_validator|2.3.0|2.4.0|minor
fastapi-core|0.162.0|0.168.4|minor
opentelemetry-exporter-otlp-proto-common|1.45.1|1.46.1|minor
opentelemetry-exporter-otlp-proto-http|1.45.1|1.46.1|minor
griffelib|2.4.1|2.5.0|minor
uncalled-for|0.4.0|0.7.0|minor
google-cloud-bigquery-core|3.47.0|3.18.0|minor
jiter|0.18.0|0.21.0|minor
jsonpatch|1.33|1.49|minor
langsmith|0.14.17|0.18.3|minor
mdit-py-plugins|0.6.1|0.8.0|minor
mlflow-skinny|3.17.2|3.19.0|minor
mlflow-ui|3.17.2|3.19.0|minor
prettytable|3.18.0|3.19.0|minor
param|2.4.2|2.6.0|minor
panel-core|1.10.0|1.12.0|minor
panel-material-ui|0.16.6|0.18.0|minor
panel|1.10.0|1.12.0|minor
snowballstemmer|3.1.1|3.2.1|minor
pyroaring|1.1.0|1.2.0|minor
pytoolconfig|1.3.1|1.4.0|minor
rope|1.15.0|1.16.0|minor
sagemaker-core|2.28.0|2.32.0|minor
sagemaker-train|1.26.0|1.32.0|minor
sagemaker-serve|1.26.0|1.32.0|minor
sagemaker-mlops|1.26.0|1.29.0|minor
sqlalchemy-bigquery|1.17.3|1.16.0|minor
sqlglot|30.29.0|30.41.0|minor
trino-python-client|0.340.0|0.341.0|minor
slack-sdk|3.46.0|3.53.0|minor
slack-bolt|1.30.0|1.31.2|minor
termcolor|3.3.0|3.4.0|minor
llvm-openmp|23.1.5|23.1.7|patch
liblzma|5.8.3|5.8.5|patch
hf-xet|1.8.0|1.8.2|patch
yaml|0.2.5|0.2.7|patch
pyyaml|6.0.3|6.0.5|patch
charset-normalizer|3.5.2|3.5.3|patch
tqdm|4.70.1|4.70.2|patch
libcublas|12.9.2.10|12.9.3.13|patch
nccl|2.32.3.1|2.32.7.1|patch
mpc|1.4.0|1.4.1|patch
triad|1.0.3|1.0.4|patch
fontconfig|2.18.3|2.18.4|patch
libjpeg-turbo|3.2.1|3.2.2|patch
pydantic-core|2.50.2|2.50.5|patch
pydantic|2.14.2|2.14.4|patch
pygments|2.21.0|2.21.1|patch
jupyter_server|2.21.1|2.21.3|patch
decorator|5.3.1|5.3.2|patch
exceptiongroup|1.3.1|1.3.2|patch
parso|0.8.7|0.8.8|patch
jedi|0.20.1|0.20.2|patch
wcwidth|0.9.4|0.9.6|patch
s3transfer|0.19.3|0.19.5|patch
tomlkit|0.15.2|0.15.3|patch
snowflake-connector-python|4.8.0|4.8.1|patch
diskcache|5.6.3|5.6.4|patch
annotated-doc|0.0.5|0.0.7|patch
archspec|0.2.6|0.2.9|patch
cloudpickle|3.1.2|3.1.3|patch
pyparsing|3.3.3|3.3.4|patch
libglvnd|1.7.0|1.7.1|patch
libegl|1.7.0|1.7.1|patch
libglx|1.7.0|1.7.1|patch
libgl|1.7.0|1.7.1|patch
libopengl|1.7.0|1.7.1|patch
libdrm|2.4.129|2.4.134|patch
xorg-libxdamage|1.1.6|1.1.7|patch
py-spy|0.4.3|0.4.4|patch
distlib|0.4.4|0.4.5|patch
python-discovery|1.9.4|1.9.16|patch
markdown|3.11.2|3.11.4|patch
pdf2image|1.17.0|1.17.1|patch
libaec|1.1.7|1.1.8|patch
libglx-devel|1.7.0|1.7.1|patch
libgl-devel|1.7.0|1.7.1|patch
libegl-devel|1.7.0|1.7.1|patch
python-multipart|0.0.33|0.0.37|patch
fastdownload|0.0.8|0.0.10|patch
cymem|2.0.13|2.0.16|patch
preshed|3.0.13|3.0.16|patch
cython-blis|1.3.3|1.3.4|patch
spacy|3.8.16|3.8.21|patch
fugue|0.9.7|0.9.9|patch
backports.zstd|1.8.0|1.8.1|patch
bokeh|3.10.0|3.10.2|patch
libsolv|0.7.41|0.7.42|patch
frozendict|2.5.0|2.5.1|patch
dnspython|2.9.1|2.9.2|patch
fastapi-cli|0.0.32|0.0.35|patch
pydantic-settings|2.16.2|2.16.4|patch
py-key-value-aio|0.4.5|0.4.6|patch
libnuma|2.0.18|2.0.19|patch
google-crc32c|1.9.0|1.9.1|patch
google-resumable-media|2.11.0|2.11.1|patch
huey|3.5.4|3.5.5|patch
jupyter-ai-router|0.1.1|0.1.2|patch
linkify-it-py|2.2.0|2.2.3|patch
mmh3|5.3.1|5.3.2|patch
nh3|0.3.7|0.3.8|patch
pymysql|1.2.3|1.2.4|patch
libsystemd0|262.1|263|
libudev1|262.1|263|
opentelemetry-semantic-conventions|0.66b1|0.67b1|
opentelemetry-exporter-prometheus|0.66b1|0.67b1|
opentelemetry-exporter-http-transport|0.66b1|0.67b1|
opentelemetry-exporter-otlp-common|0.66b1|0.67b1|
opentelemetry-instrumentation|0.66b1|0.67b1|
opentelemetry-instrumentation-threading|0.66b1|0.67b1|

### New

Package | Version
---|---
turbohtml|1.17.5
meteorjson|3.13.0
events|0.5
opensearch-protobufs|1.7.0

### Removed

Package | Last Version
---|---
webencodings|0.6.1
bleach|6.4.0
tinycss2|1.4.0
bleach-with-css|6.4.0
cachebox|5.2.3
google-api-core-grpc|2.29.0
