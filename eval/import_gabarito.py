"""Converte o CSV baixado da planilha em eval/golden/triage.jsonl.

Uso: uv run python eval/import_gabarito.py gabarito.csv
"""

import csv
import json
import sys
from pathlib import Path

LABELS = {"Corrigir": "corrigir", "Descartar": "descartar", "Perguntar": "perguntar"}
CATEGORIES = {
    "Fora do produto": "fora_do_produto",
    "Decisão do projeto": "decisao",
    "Regra errou": "regra_errou",
}


def convert(rows: list[dict]) -> tuple[list[dict], list[str]]:
    out, problems = [], []
    for r in rows:
        label = LABELS.get(r["Classe"].strip())
        category = CATEGORIES.get(r["Motivo do descarte"].strip())
        reason = r["Explicação em uma linha"].strip()
        proof = r["Onde está a decisão"].strip()
        only_me = r["Só eu sabia?"].strip()
        if label is None:
            problems.append(f"{r['ID']}: falta a classe")
        if not reason:
            problems.append(f"{r['ID']}: falta a explicação")
        if label == "descartar" and category is None:
            problems.append(f"{r['ID']}: descarte sem motivo")
        if label == "descartar" and not proof and only_me != "Sim":
            problems.append(f"{r['ID']}: descarte sem prova")
        out.append({
            "id": r["ID"], "repo": r["Repositório"], "path": r["Arquivo"],
            "line": int(r["Linha"]), "rule": r["Regra"], "label": label,
            "category": category, "evidence": proof, "reason": reason,
            "only_owner_knew": only_me == "Sim",
        })
    return out, problems


def main() -> int:
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
        sample = f.readline()
        f.seek(0)
        rows = list(csv.DictReader(f, delimiter=";" if sample.count(";") > sample.count(",") else ","))
    out, problems = convert(rows)
    if problems:
        print("\n".join(problems))
        return 1
    target = Path(__file__).parent / "golden" / "triage.jsonl"
    target.write_text("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out), encoding="utf-8")
    print(f"{len(out)} achados em {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
