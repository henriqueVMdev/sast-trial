create extension if not exists vector;

-- um repositório num commit fixo
create table scans (
  id               uuid primary key,
  repo             text not null,
  commit_sha       text not null,
  semgrep_version  text not null,
  ruleset          text not null,
  created_at       timestamptz default now()
);

-- o que o Semgrep achou
create table findings (
  id           bigserial primary key,
  scan_id      uuid not null references scans(id),
  rule_id      text not null,
  cwe          text,
  path         text not null,
  line_start   int not null,
  line_end     int not null,
  snippet      text not null,
  severity     text not null,
  confidence   text,
  fingerprint  text not null         -- regra + caminho + trecho normalizado
);
create index on findings (fingerprint);

-- o que é buscado
create table chunks (
  id          bigserial primary key,
  source      text not null check (source in ('code', 'decision', 'reference')),
  repo        text,                  -- null na referência
  commit_sha  text,
  path        text not null,
  line_start  int,
  line_end    int,
  text        text not null,
  emb_a       vector(384),
  emb_b       vector(1024)
);
create index on chunks (source, repo);
create index on chunks using hnsw (emb_a vector_cosine_ops);
create index on chunks using hnsw (emb_b vector_cosine_ops);

-- a memória do projeto: só entra o que uma pessoa aprovou
create table decisions (
  id              uuid primary key,
  repo            text not null,
  rule_id         text,
  path_glob       text,              -- onde a decisão vale
  reason          text not null,
  condition       text,              -- até quando vale
  evidence_path   text,              -- null = declarada pelo dono, sem prova
  evidence_line   int,
  evidence_quote  text,              -- se o trecho mudar, a decisão cai
  commit_sha      text not null,
  approved_by     text not null,
  created_at      timestamptz default now(),
  revoked_at      timestamptz
);

-- a resposta do agente para cada achado
create table triages (
  id          uuid primary key,
  finding_id  bigint not null references findings(id),
  label       text not null check (label in ('corrigir', 'descartar', 'perguntar')),
  category    text check (category in ('fora_do_produto', 'decisao', 'regra_errou')),
  reason      text not null,
  evidence    jsonb not null default '[]',
  tokens_in   int, tokens_out int, cost_usd numeric(10,6),
  created_at  timestamptz default now(),
  check (label <> 'descartar'
         or (category is not null and jsonb_array_length(evidence) > 0))
);

-- escritas que esperam aprovação
create table pending_actions (
  id          uuid primary key,
  triage_id   uuid references triages(id),
  payload     jsonb not null,
  status      text not null default 'pending'
              check (status in ('pending', 'approved', 'rejected', 'expired')),
  expires_at  timestamptz not null
);
