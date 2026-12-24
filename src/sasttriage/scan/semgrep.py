"""Lê o JSON do Semgrep e guarda só os achados de segurança (os que têm CWE)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Finding:
    rule: str
    cwe: str
    path: str
    line_start: int
    line_end: int
    severity: str
    confidence: str | None


@dataclass(frozen=True)
class ScanReport:
    version: str
    findings: list[Finding]
    errors: list[str]  # nunca esconda: arquivo não lido é ponto cego


def parse(data: dict) -> ScanReport:
    findings = []
    for r in data["results"]:
        meta = r["extra"].get("metadata", {})
        cwe = meta.get("cwe")
        if not cwe:
            continue
        first = cwe[0] if isinstance(cwe, list) else cwe
        findings.append(
            Finding(
                rule=r["check_id"].split(".")[-1],
                cwe=first.split(":")[0],
                path=r["path"],
                line_start=r["start"]["line"],
                line_end=r["end"]["line"],
                severity=r["extra"]["severity"],
                confidence=meta.get("confidence"),
            )
        )
    errors = [f"{e.get('path', '?')}: {e.get('message', '')}" for e in data.get("errors", [])]
    return ScanReport(data.get("version", "?"), findings, errors)
