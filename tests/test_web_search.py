import pytest

import duckduckgo_search
from tools.web_search import DuckDuckGoSearchTool


class _FakeDDGS:
    def __init__(self, results):
        self._results = results

    def text(self, query, max_results):  # noqa: ARG002
        return self._results


def test_web_search_formats_results(monkeypatch):
    fake_results = [
        {"title": "Title 1", "href": "https://example.com/1", "body": "Body 1"},
        {"title": "Title 2", "href": "https://example.com/2", "body": "Body 2"},
    ]

    monkeypatch.setattr(duckduckgo_search, "DDGS", lambda **kwargs: _FakeDDGS(fake_results))

    tool = DuckDuckGoSearchTool(max_results=2)
    output = tool.forward("query")

    assert "## Search Results" in output
    assert "[Title 1](https://example.com/1)" in output
    assert "Body 2" in output


def test_web_search_raises_on_empty_results(monkeypatch):
    monkeypatch.setattr(duckduckgo_search, "DDGS", lambda **kwargs: _FakeDDGS([]))

    tool = DuckDuckGoSearchTool(max_results=2)
    with pytest.raises(Exception, match="No results found"):
        tool.forward("query")
