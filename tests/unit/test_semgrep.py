import json
from pathlib import Path

from sasttriage.scan.semgrep import parse

DATA = json.loads((Path(__file__).parents[1] / "fixtures/semgrep.json").read_text())


def test_so_entra_achado_com_cwe():
    report = parse(DATA)
    assert [(f.rule, f.cwe, f.line_start) for f in report.findings] == [
        ("regra-lista", "CWE-89", 10),
        ("regra-texto", "CWE-78", 3),
    ]


def test_erro_de_scan_aparece():
    assert parse(DATA).errors == ["quebrado.js: Syntax error"]
