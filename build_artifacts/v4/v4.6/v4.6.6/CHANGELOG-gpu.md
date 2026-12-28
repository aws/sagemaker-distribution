# Change log: 4.6.6 (gpu)

This page lists all package changes since the previous release (4.6.5).

## Direct dependencies

> [!NOTE]
> These packages are explicitly included in the image. Their updates follow SageMaker Distribution's [versioning strategy](https://github.com/aws/sagemaker-distribution#versioning-strategy).

### Changed

Package | Previous Version | Current Version | Change Type
---|---|---|---
amazon-sagemaker-sql-magic|0.1.4|0.1.5|patch
amazon_sagemaker_sql_editor|0.2.8|0.2.9|patch
sagemaker-studio-dataengineering-sessions|1.3.29|1.3.30|patch

## Indirect dependencies

> [!NOTE]
> These packages are pulled in automatically to satisfy the requirements of the direct dependencies. Their versions may vary between releases.

### Changed

Package | Previous Version | Current Version | Change Type
---|---|---|---
caio|0.12.10|1.0.1|major
webcolors|25.10.0|26.12.1|major
python-slugify|9.2.0|10.0.1|major
gdown|6.5.2|7.0.1|major
thinc|8.3.13|10.0.0|major
interface_meta|1.3.0|2.0.1|major
conda-index|0.13.0|26.12.0|major
conda-pypi|0.13.0|26.12.0|major
sse-starlette|3.7.1|5.0.0|major
uuid-utils|0.17.0|1.3.0|major
python-flatbuffers|25.12.19|26.12.11|major
opensearch-py|2.5.0|3.2.0|major
oracledb|3.4.2|26.2.0|major
libxcrypt|4.4.38|4.5.2|minor
filelock|4.3.2|4.7.0|minor
idna|3.20|3.22|minor
libnghttp2|1.71.0|1.72.0|minor
fontconfig|2.18.4|2.19.0|minor
freetype|2.15.0|2.13.3|minor
annotated-types|0.8.0|0.9.0|minor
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
hyperframe|6.1.0|6.2.1|minor
jupyterlab_server|2.28.1|2.29.0|minor
pyopenssl|26.4.0|26.5.1|minor
sqlparse|0.5.0|0.6.1|minor
authlib|1.9.10|1.10.0|minor
qt6-main|6.8.3|6.9.0|minor
pyside6|6.8.3|6.9.0|minor
opentelemetry-api|1.45.2|1.46.1|minor
opentelemetry-sdk|1.45.2|1.46.1|minor
opentelemetry-proto|1.45.1|1.46.1|minor
smart_open|10.0.1|10.1.0|minor
markdown-it-py|4.3.0|4.4.0|minor
regex|2026.11.30|2026.12.31|minor
imageio|2.38.2|2.39.0|minor
starlette|1.10.0|1.11.2|minor
uvloop|0.23.0|0.24.0|minor
plum-dispatch|2.10.1|2.11.0|minor
typer|0.29.3|0.30.1|minor
smart-open|10.0.1|10.1.0|minor
weasel|1.0.1|1.1.0|minor
awswrangler|3.18.0|3.19.0|minor
black|26.10.1|26.12.0|minor
conda-libmamba-solver|26.10.1|26.12.0|minor
py-rattler|0.28.1|0.30.2|minor
conda-rattler-solver|26.11.0|26.12.0|minor
cyclopts|5.6.0|5.10.0|minor
databricks-sdk|0.171.0|0.180.0|minor
deepdiff|9.2.1|9.3.0|minor
deltalake|1.6.6|1.7.0|minor
opentelemetry-exporter-otlp-proto-common|1.45.1|1.46.1|minor
opentelemetry-exporter-otlp-proto-http|1.45.1|1.46.1|minor
griffelib|2.4.1|2.5.0|minor
uncalled-for|0.6.3|0.7.0|minor
jiter|0.19.0|0.21.0|minor
jsonpatch|1.48|1.49|minor
langsmith|0.16.6|0.18.3|minor
mdit-py-plugins|0.7.0|0.8.0|minor
param|2.5.0|2.6.0|minor
panel-core|1.11.2|1.12.0|minor
panel-material-ui|0.17.0|0.18.0|minor
panel|1.11.2|1.12.0|minor
snowballstemmer|3.1.1|3.2.1|minor
sagemaker-core|2.31.0|2.32.0|minor
sagemaker-train|1.31.0|1.32.0|minor
sagemaker-serve|1.31.0|1.32.0|minor
sqlalchemy-bigquery|1.17.3|1.19.0|minor
sqlglot|30.36.0|30.41.0|minor
trino-python-client|0.340.0|0.341.0|minor
slack-sdk|3.48.0|3.53.0|minor
slack-bolt|1.30.0|1.31.2|minor
termcolor|3.3.0|3.4.0|minor
liblzma|5.8.3|5.8.5|patch
hf-xet|1.8.0|1.8.2|patch
pyyaml|6.0.3|6.0.5|patch
tqdm|4.70.1|4.70.2|patch
libcublas|12.9.2.10|12.9.3.13|patch
libjpeg-turbo|3.2.1|3.2.2|patch
tornado|6.6.1|6.6.2|patch
soupsieve|4.1.4|4.1.6|patch
pygments|2.21.0|2.21.1|patch
jupyter_server|2.21.1|2.21.3|patch
debugpy|1.8.22|1.8.23|patch
parso|0.8.7|0.8.8|patch
jedi|0.20.1|0.20.2|patch
wcwidth|0.9.5|0.9.6|patch
s3transfer|0.19.3|0.19.5|patch
tomlkit|0.15.2|0.15.3|patch
diskcache|5.6.3|5.6.4|patch
archspec|0.2.6|0.2.9|patch
pyparsing|3.3.3|3.3.4|patch
libglvnd|1.7.0|1.7.1|patch
libegl|1.7.0|1.7.1|patch
libglx|1.7.0|1.7.1|patch
libgl|1.7.0|1.7.1|patch
libopengl|1.7.0|1.7.1|patch
libdrm|2.4.129|2.4.134|patch
xorg-libxdamage|1.1.6|1.1.7|patch
google-auth|2.63.1|2.63.7|patch
distlib|0.4.4|0.4.5|patch
python-discovery|1.9.9|1.9.16|patch
charls|2.4.5|2.4.6|patch
libglx-devel|1.7.0|1.7.1|patch
libgl-devel|1.7.0|1.7.1|patch
libegl-devel|1.7.0|1.7.1|patch
fastcore|2.3.13|2.3.46|patch
python-multipart|0.0.34|0.0.37|patch
python-dotenv|1.2.4|1.2.5|patch
python-fasthtml|0.15.1|0.15.16|patch
fastdownload|0.0.8|0.0.11|patch
cymem|2.0.13|2.0.16|patch
preshed|3.0.13|3.0.16|patch
cython-blis|1.3.3|1.3.4|patch
spacy|3.8.16|3.8.21|patch
libsolv|0.7.41|0.7.42|patch
frozendict|2.5.0|2.5.1|patch
coverage|7.18.0|7.18.1|patch
fastapi-cli|0.0.32|0.0.35|patch
pydantic-settings|2.16.3|2.16.4|patch
libnuma|2.0.18|2.0.19|patch
google-crc32c|1.9.0|1.9.1|patch
google-resumable-media|2.11.0|2.11.1|patch
google-cloud-bigquery-core|3.47.0|3.47.2|patch
huey|3.5.4|3.5.6|patch
jupyter-ai-router|0.1.1|0.1.2|patch
linkify-it-py|2.2.0|2.2.3|patch
mmh3|5.3.1|5.3.2|patch
libsystemd0|262.2|263|
libudev1|262.2|263|
opentelemetry-semantic-conventions|0.66b2|0.67b1|
opentelemetry-exporter-prometheus|0.66b3|0.67b1|
opentelemetry-exporter-http-transport|0.66b1|0.67b1|
opentelemetry-exporter-otlp-common|0.66b1|0.67b1|
opentelemetry-instrumentation|0.66b2|0.67b1|
opentelemetry-instrumentation-threading|0.66b2|0.67b1|

### New

Package | Version
---|---
turbohtml|1.18.2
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
cachebox|6.2.11
