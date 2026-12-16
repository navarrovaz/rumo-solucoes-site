-- Avaliações e comentários do blog (2026-12-16). Rodar uma vez no SQL Editor de um projeto Supabase.
-- Depois, preencher API.url (Project URL) e API.chave (chave pública "anon") em modelo.mjs e gerar as páginas de novo.
-- O visitante só consegue: enviar nota, ler o resumo das notas, enviar comentário e ler comentários aprovados (sem o e-mail).
-- Moderação: em Table Editor > comentarios, marcar "aprovado" para o comentário aparecer no site.

create table if not exists public.avaliacoes (
  id bigint generated always as identity primary key,
  artigo text not null check (char_length(artigo) between 1 and 120),
  nota smallint not null check (nota between 1 and 5),
  criado_em timestamptz not null default now()
);

create table if not exists public.comentarios (
  id bigint generated always as identity primary key,
  artigo text not null check (char_length(artigo) between 1 and 120),
  nome text not null check (char_length(nome) between 1 and 80),
  email text not null check (char_length(email) between 3 and 120),
  texto text not null check (char_length(texto) between 1 and 2000),
  aprovado boolean not null default false,
  criado_em timestamptz not null default now()
);

alter table public.avaliacoes enable row level security;
alter table public.comentarios enable row level security;

-- notas: o visitante só insere; a média sai pela view
create policy "inserir nota" on public.avaliacoes for insert to anon with check (true);
create or replace view public.avaliacoes_resumo with (security_invoker = false) as
  select artigo, round(avg(nota)::numeric, 2) as media, count(*)::int as total from public.avaliacoes group by artigo;
revoke all on public.avaliacoes from anon;
grant insert (artigo, nota) on public.avaliacoes to anon;
grant select on public.avaliacoes_resumo to anon;

-- comentários: o visitante insere sempre como não aprovado e só lê os aprovados, sem o e-mail
create policy "inserir comentario" on public.comentarios for insert to anon with check (aprovado = false);
create policy "ler aprovados" on public.comentarios for select to anon using (aprovado = true);
revoke all on public.comentarios from anon;
grant insert (artigo, nome, email, texto) on public.comentarios to anon;
grant select (artigo, nome, texto, criado_em, aprovado) on public.comentarios to anon;
