import ast
from pathlib import Path


def test_codeagent_tools_include_expected_entries():
    app_path = Path(__file__).resolve().parents[1] / "app.py"
    tree = ast.parse(app_path.read_text(encoding="utf-8"))

    tools = None
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "CodeAgent":
            for kw in node.keywords:
                if kw.arg == "tools" and isinstance(kw.value, ast.List):
                    tools = [elt.id for elt in kw.value.elts if isinstance(elt, ast.Name)]
                    break

    assert tools is not None, "Could not find CodeAgent tools list in app.py"
    assert "final_answer" in tools
    assert "web_search" in tools
    assert "visit_webpage" in tools
    assert "image_generation_tool" in tools
