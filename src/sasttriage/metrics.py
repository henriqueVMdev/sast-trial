"""VOCÊ ESCREVE. Métricas da busca. Os testes dizem o que cada função deve fazer."""

from collections.abc import Hashable, Sequence


def recall_at_k(ranked: Sequence[Hashable], relevant: set, k: int) -> float:
    """Dos itens certos, que fração apareceu nos k primeiros?

    Sem nenhum item certo, a conta não existe: levante ValueError.
    """
    raise NotImplementedError


def reciprocal_rank(ranked: Sequence[Hashable], relevant: set) -> float:
    """1 dividido pela posição do primeiro item certo. 0 se nenhum apareceu."""
    raise NotImplementedError
