import pytest

from sasttriage.metrics import recall_at_k, reciprocal_rank


@pytest.mark.parametrize("k, expected", [(1, 0.0), (2, 0.5), (3, 0.5), (4, 1.0), (99, 1.0)])
def test_recall(k, expected):
    assert recall_at_k(["x", "a", "y", "b"], {"a", "b"}, k) == expected


def test_recall_item_repetido_conta_uma_vez():
    assert recall_at_k(["a", "a"], {"a", "b"}, 2) == 0.5


def test_recall_sem_item_certo():
    with pytest.raises(ValueError):
        recall_at_k(["a"], set(), 5)


@pytest.mark.parametrize("ranked, expected", [
    (["a", "x"], 1.0),
    (["x", "y", "a", "b"], 1 / 3),
    (["x", "y"], 0.0),
    ([], 0.0),
])
def test_reciprocal_rank(ranked, expected):
    assert reciprocal_rank(ranked, {"a", "b"}) == pytest.approx(expected)
