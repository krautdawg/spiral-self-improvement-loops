from src.triage import triage


class FakeDb:
    def execute(self, *args):
        pass


class FakeLlm:
    def complete(self, prompt):
        return "nonsense"


def test_unknown_answer_goes_to_other():
    assert triage(FakeDb(), FakeLlm(), {"id": 1, "body": "hi"}) == "other"
