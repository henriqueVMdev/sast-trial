# sast-triage

Agente que recebe os achados do Semgrep e separa falha real de falso positivo, citando a prova. Em construção.

## Rodar

```bash
uv sync
uv run pytest
cp .env.example .env    # troque a senha
docker compose up -d
```

## Estado

- [ ] Fase 1: gabarito e regras simples
- [ ] Fase 2: embeddings e busca híbrida
- [ ] Fase 3: agente e segurança
- [ ] Fase 4: entrega

## Depois da v1
