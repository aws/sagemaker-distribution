# Change log: 5.2.0 (gpu)

This page lists all package changes since the previous release (5.1.1).

## Direct dependencies

> [!NOTE]
> These packages are explicitly included in the image. Their updates follow SageMaker Distribution's [versioning strategy](https://github.com/aws/sagemaker-distribution#versioning-strategy).

### Changed

Package | Previous Version | Current Version | Change Type
---|---|---|---
strands-agents|0.3.0|1.68.0|major
uvicorn|0.54.0|0.55.0|minor
langchain-aws|1.9.3|1.10.0|minor
sagemaker-mlflow|0.5.0|0.7.0|minor
strands-agents-mcp-server|0.1.2|0.4.0|minor
strands-agents-tools|0.1.9|0.9.0|minor
uv|0.13.9|0.13.10|patch

## Indirect dependencies

> [!NOTE]
> These packages are pulled in automatically to satisfy the requirements of the direct dependencies. Their versions may vary between releases.

### Changed

Package | Previous Version | Current Version | Change Type
---|---|---|---
filelock|3.32.6|4.3.2|major
rdma-core|65.0|66.0|major
pillow|11.3.0|13.0.0|major
smart_open|9.0.6|10.0.1|major
python-xxhash|3.7.0|4.1.0|major
smart-open|9.0.6|10.0.1|major
libexpat|2.9.0|2.11.0|minor
ca-certificates|2026.10.23|2026.11.20|minor
certifi|2026.10.23|2026.11.20|minor
httpx|0.28.1|0.29.0|minor
packaging|26.3|26.4|minor
mkl|2026.1.0|2026.2.1|minor
libfreetype6|2.14.3|2.15.0|minor
libfreetype|2.14.3|2.15.0|minor
freetype|2.14.3|2.15.0|minor
narwhals|2.29.0|2.30.0|minor
argon2-cffi-bindings|26.1.0|26.2.0|minor
babel|2.18.0|2.19.0|minor
lxml|6.1.3|6.2.1|minor
fonttools|4.68.0|4.69.1|minor
google-auth|2.62.2|2.63.1|minor
fastcore|2.2.45|2.3.13|minor
python-fasthtml|0.14.26|0.15.1|minor
bcrypt|5.0.0|5.1.0|minor
mypy_extensions|1.1.0|1.2.0|minor
simdjson|5.1.1|5.3.0|minor
coverage|7.17.4|7.18.0|minor
cyclopts|5.5.2|5.6.0|minor
databricks-sdk|0.169.0|0.171.0|minor
uvloop|0.22.1|0.23.0|minor
uvicorn-standard|0.54.0|0.55.0|minor
uncalled-for|0.4.0|0.6.3|minor
freetds|1.5.22|1.6|minor
langsmith|0.15.1|0.16.4|minor
param|2.4.2|2.5.0|minor
panel-core|1.10.0|1.11.2|minor
panel-material-ui|0.16.6|0.17.0|minor
panel|1.10.0|1.11.2|minor
pytoolconfig|1.3.1|1.4.0|minor
rope|1.15.2|1.16.0|minor
sagemaker-core|2.30.0|2.31.0|minor
sagemaker-train|1.30.0|1.31.0|minor
sagemaker-serve|1.30.0|1.31.0|minor
sqlglot|30.33.0|30.36.0|minor
llvm-openmp|23.1.6|23.1.7|patch
yaml|0.2.5|0.2.7|patch
charset-normalizer|3.5.2|3.5.3|patch
typer|0.29.2|0.29.3|patch
nccl|2.32.6.1|2.32.7.1|patch
libglib|2.90.1|2.90.2|patch
platformdirs|4.14.8|4.14.9|patch
soupsieve|4.1.3|4.1.4|patch
decorator|5.3.1|5.3.2|patch
wcwidth|0.9.4|0.9.5|patch
snowflake-connector-python|4.8.0|4.8.1|patch
authlib|1.9.9|1.9.10|patch
libvulkan-loader|1.4.357.0|1.4.363.0|patch
python-discovery|1.9.6|1.9.9|patch
virtualenv|21.15.9|21.15.14|patch
regex|2026.11.19|2026.11.30|patch
markdown|3.11.3|3.11.4|patch
pdf2image|1.17.0|1.17.1|patch
tifffile|2026.11.16|2026.11.26|patch
glib-tools|2.90.1|2.90.2|patch
backports.zstd|1.8.0|1.8.1|patch
bokeh|3.10.0|3.10.2|patch
sse-starlette|3.7.0|3.7.1|patch
langchain-core|1.8.4|1.8.5|patch
ormsgpack|1.13.0|1.13.1|patch
langgraph|1.2.24|1.2.25|patch
opentelemetry-exporter-prometheus|0.66b2|0.66b3|

### New

Package | Version
---|---
zlib-ng|2.3.3
markdownify|1.2.4
