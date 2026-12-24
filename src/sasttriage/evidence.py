"""VOCÊ ESCREVE. Confere se a prova citada pelo agente existe de verdade."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Evidence:
    path: str
    line: int  # começa em 1
    quote: str


def is_valid(repo: Path, ev: Evidence) -> bool:
    """True só se o arquivo existe dentro de `repo` e a linha contém o trecho.

    Desconfie de tudo: o caminho e o trecho vêm de um LLM.
    """
    raise NotImplementedError
