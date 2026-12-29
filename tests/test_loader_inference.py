"""Automatic format detection should not depend on the first document."""

from nervaluate import Evaluator


def test_empty_leading_document_with_span_dictionaries() -> None:
    docs = [[], [{"label": "PER", "start": 0, "end": 1}]]
    result = Evaluator(docs, docs, tags=["PER"]).evaluate()
    assert result["overall"]["strict"].correct == 1
    assert result["overall_indices"]["strict"].correct_indices == [(1, 0)]


def test_only_predictions_have_entities() -> None:
    predicted = [[], [{"label": "PER", "start": 0, "end": 1}]]
    result = Evaluator([[], []], predicted, tags=["PER"]).evaluate()
    assert result["overall"]["strict"].spurious == 1


def test_empty_leading_document_with_bio_tags() -> None:
    docs = [[], ["B-PER", "I-PER"]]
    result = Evaluator(docs, docs, tags=["PER"]).evaluate()
    assert result["overall"]["strict"].correct == 1


def test_all_documents_empty() -> None:
    result = Evaluator([[], []], [[], []], tags=["PER"]).evaluate()
    assert result["overall"]["strict"].possible == 0
