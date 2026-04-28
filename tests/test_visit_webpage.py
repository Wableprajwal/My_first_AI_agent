from tools.visit_webpage import VisitWebpageTool


class _FakeResponse:
    def __init__(self, text: str):
        self.text = text

    def raise_for_status(self):
        return None


def test_visit_webpage_success(monkeypatch):
    tool = VisitWebpageTool()

    def fake_get(url, timeout):  # noqa: ARG001
        return _FakeResponse("<html><body><h1>Hello</h1><p>World</p></body></html>")

    monkeypatch.setattr("requests.get", fake_get)
    output = tool.forward("https://example.com")

    assert "Hello" in output
    assert "World" in output


def test_visit_webpage_timeout(monkeypatch):
    import requests

    tool = VisitWebpageTool()

    def fake_get(url, timeout):  # noqa: ARG001
        raise requests.exceptions.Timeout()

    monkeypatch.setattr("requests.get", fake_get)
    output = tool.forward("https://example.com")

    assert "timed out" in output.lower()
