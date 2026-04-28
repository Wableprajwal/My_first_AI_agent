from tools.final_answer import FinalAnswerTool


def test_final_answer_returns_string_as_is():
    tool = FinalAnswerTool()
    assert tool.forward("done") == "done"


def test_final_answer_returns_object_as_is():
    tool = FinalAnswerTool()
    payload = {"ok": True, "count": 2}
    assert tool.forward(payload) is payload
