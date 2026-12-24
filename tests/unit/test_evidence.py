import pytest

from sasttriage.evidence import Evidence, is_valid


@pytest.mark.parametrize("path, line, quote, expected", [
    ("app.py", 2, "check(x)", True),
    ("app.py", 1, "check(x)", False),     # trecho existe, linha errada
    ("app.py", 99, "check(x)", False),    # linha não existe
    ("app.py", 0, "check(x)", False),     # linha começa em 1
    ("outro.py", 2, "check(x)", False),   # arquivo não existe
    ("../fora.py", 1, "segredo", False),  # fora do repositório
    ("app.py", 2, "", False),             # citação vazia
    ("app.py", 2, "   ", False),          # citação só com espaços
])
def test_evidence(tmp_path, path, line, quote, expected):
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "app.py").write_text("x = read()\n   check(x)\n")
    (tmp_path / "fora.py").write_text("segredo\n")
    assert is_valid(repo, Evidence(path, line, quote)) is expected


def test_link_que_aponta_para_fora(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    (tmp_path / "fora.py").write_text("segredo\n")
    try:
        (repo / "atalho.py").symlink_to(tmp_path / "fora.py")
    except OSError:
        pytest.skip("o Windows só cria link com permissão especial")
    assert is_valid(repo, Evidence("atalho.py", 1, "segredo")) is False
