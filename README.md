<!-- markdownlint-disable MD030 -->

# Hanzo Flow

[![Open in Hanzo](https://hanzo.app/badges/open-in-hanzo.svg)](https://hanzo.app/dev/open?repo=github.com/hanzoai/flow&ref=main&action=open) [![Edit with Hanzo](https://hanzo.app/badges/edit-with-hanzo.svg)](https://hanzo.app/dev/open?repo=github.com/hanzoai/flow&ref=main&action=edit) [![Deploy with Hanzo](https://hanzo.app/badges/deploy-with-hanzo.svg)](https://hanzo.app/dev/open?repo=github.com/hanzoai/flow&ref=main&action=deploy)

[![Release Notes](https://img.shields.io/github/release/hanzoai/flow?style=flat-square)](https://github.com/hanzoai/flow/releases)
[![PyPI - License](https://img.shields.io/badge/license-MIT-orange)](https://opensource.org/licenses/MIT)
[![PyPI - Downloads](https://img.shields.io/pypi/dm/hanzoflow?style=flat-square)](https://pypistats.org/packages/hanzoflow)

**Hanzo Flow** is a powerful platform for building and deploying AI-powered agents and workflows. It provides developers with both a visual authoring experience and built-in API and MCP servers that turn every workflow into a tool that can be integrated into applications built on any framework or stack. Hanzo Flow comes with batteries included and supports all major LLMs, vector databases and a growing library of AI tools.

## Highlight features

- **Visual builder interface** to quickly get started and iterate.
- **Source code access** lets you customize any component using Python.
- **Interactive playground** to immediately test and refine your flows with step-by-step control.
- **Multi-agent orchestration** with conversation management and retrieval.
- **Deploy as an API** or export as JSON for Python apps.
- **Deploy as an MCP server** and turn your flows into tools for MCP clients.
- **Observability** with LangSmith, LangFuse and other integrations.
- **Enterprise-ready** security and scalability.

## Quickstart

### Install locally (recommended)

Requires Python 3.10-3.13 and [uv](https://docs.astral.sh/uv/getting-started/installation/) (recommended package manager).

#### Install

From a fresh directory, run:
```shell
uv pip install hanzoflow -U
```

#### Run

To start Hanzo Flow, run:
```shell
uv run hanzoflow run
```

Hanzo Flow starts at http://127.0.0.1:7860.

## Other install options

### Run from source
If you've cloned this repository and want to contribute, run this command from the repository root:
```shell
make run_cli
```
For more information, see [DEVELOPMENT.md](./DEVELOPMENT.md).

#### Local Engine starter flows

The Starter Projects folder includes **Local Engine RAG**, **Local Engine Router**,
and **Local Engine Tool Agent**. Start two local [Hanzo Engine](https://github.com/hanzoai/engine)
servers before running them. The commands below use the model names and ports
configured in the templates. Run each server in its own terminal.

```sh
hanzo-engine serve -m zenlm/zen-nano-0.6b --host 127.0.0.1 -p 1234 \
  --no-advertise --served-model-name zen-nano --cpu --dtype f32
hanzo-engine serve --host 127.0.0.1 -p 1235 --no-advertise \
  --served-model-name all-MiniLM-L6-v2 embedding \
  -m sentence-transformers/all-MiniLM-L6-v2 --cpu --dtype f32
```

If a model is already downloaded, pass its local directory to `-m`. Each server
should report its alias at `/v1/models`. The templates use `local-engine` as a
placeholder for clients that require a key when talking to an unauthenticated
loopback server.

From a source checkout, install the locked Python dependencies and run the
starter schema and execution tests against those servers.

```sh
uv sync --frozen --extra postgresql
HANZO_FLOW_TEST_LOCAL_ENGINE=1 uv run --frozen pytest -q \
  src/backend/tests/unit/template/test_local_engine_starters.py
```

### Docker
Start a Hanzo Flow container with default settings:
```shell
docker run -p 7860:7860 hanzoai/flow:latest
```
Hanzo Flow is available at http://localhost:7860/.

## Deployment

Hanzo Flow is completely open source and you can deploy it to all major deployment clouds.

## SDKs

Native SDKs for the canonical `/v1/flow/*` API (`https://api.hanzo.ai`) and embedded `flow-core` DAG engines:

- **Python**: [`src/sdk`](./src/sdk/README.md) (`hanzo-flow-sdk`)
- **Go**: [`sdk/go`](./sdk/go/README.md) (`github.com/hanzoai/flow/sdk/go`, zero external deps)
- **Rust**: [`sdk/rust`](./sdk/rust/README.md) (`hanzo-flow-sdk`)
- **C++20**: [`sdk/cpp`](./sdk/cpp/README.md) (`hanzo::flow` core DAG + `libcurl` REST client)

See [`sdk/README.md`](./sdk/README.md) for the full API surface and examples.

## Contribute

We welcome contributions from developers of all levels. If you'd like to contribute, please check our [contributing guidelines](./CONTRIBUTING.md) and help make Hanzo Flow more accessible.

