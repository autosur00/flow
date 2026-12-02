import json
import os
from pathlib import Path

import pytest
from flow.utils.template_validation import validate_flow_can_build, validate_template_structure
from lfx.graph import Graph

STARTERS = Path("src/backend/base/flow/initial_setup/starter_projects")
STARTER_NAMES = ("RAG", "Router", "Tool Agent")


@pytest.fixture
def local_engine_starter(name):
    path = STARTERS / f"Local Engine {name}.json"
    return json.loads(path.read_text(encoding="utf-8"))


@pytest.mark.parametrize("name", STARTER_NAMES)
def test_local_engine_starter_schema(name, local_engine_starter):
    assert not validate_template_structure(local_engine_starter, name)
    assert not validate_flow_can_build(local_engine_starter, name)
    nodes = local_engine_starter["data"]["nodes"]
    assert len({node["id"] for node in nodes}) == len(nodes)


@pytest.mark.asyncio(loop_scope="module")
@pytest.mark.skipif(
    os.environ.get("HANZO_FLOW_TEST_LOCAL_ENGINE") != "1",
    reason="Requires local Hanzo Engine chat and embedding servers",
)
@pytest.mark.parametrize(
    ("name", "message", "expected"),
    [
        ("RAG", "How long can I borrow a book?", "21 days"),
        ("Router", "Where can I borrow a book?", "Route: library"),
        ("Router", "What is tomorrow's weather forecast?", "Route: general help"),
        ("Tool Agent", "Use the calculator for 17 * 23.", "391"),
    ],
)
async def test_local_engine_starter_execution(name, message, expected, local_engine_starter, monkeypatch):
    monkeypatch.setenv("FLOW_DEACTIVATE_TRACING", "true")
    graph = Graph.from_payload(local_engine_starter)
    results = await graph.arun([{"input_value": message}])
    messages = [
        result.results["message"]
        for result in results[0].outputs
        if result and result.results.get("message") and result.results["message"].text
    ]
    assert len(messages) == 1
    assert expected in messages[0].text
    if name == "Tool Agent":
        assert any(
            getattr(content, "name", None) == "calculator"
            for block in messages[0].content_blocks
            for content in block.contents
        )
