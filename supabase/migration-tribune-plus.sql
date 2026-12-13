-- FOOTZONE — ZoneTribune+ : classement, meilleurs buteurs, pronos des fans (1 / N / 2)
-- Même clé football-data.org que ZoneTribune (déjà enregistrée). À coller dans Supabase > SQL Editor > Run.

-- 1) Classements et buteurs
create table if not exists public.pro_classement (
  ligue text, groupe text default '', pos int, equipe_id int, equipe text,
  joues int, g int, n int, p int, bp int, bc int, diff int, pts int, forme text, maj timestamptz default now(),
  primary key (ligue, groupe, equipe_id));
create table if not exists public.pro_buteurs (
  ligue text, rang int, joueur text, equipe text, buts int, passes int, penaltys int, maj timestamptz default now(),
  primary key (ligue, rang));
alter table public.pro_classement enable row level security;
alter table public.pro_buteurs enable row level security;
drop policy if exists "classement lisible" on public.pro_classement;
drop policy if exists "buteurs lisibles" on public.pro_buteurs;
create policy "classement lisible" on public.pro_classement for select using (true);
create policy "buteurs lisibles" on public.pro_buteurs for select using (true);
grant select on public.pro_classement, public.pro_buteurs to anon, authenticated;

create or replace function public.pro_refresh_classements() returns text
language plpgsql security definer set search_path = public as $$
declare lg text; nom text; j jsonb; st jsonb; r jsonb; s jsonb; i int; n int := 0; b int := 0;
begin
  foreach lg in array array['FL1', 'CL'] loop
    nom := case lg when 'CL' then 'Ligue des champions' else 'Ligue 1' end;
    begin
      j := public._pro_get('/competitions/' || lg || '/standings');
      delete from public.pro_classement where ligue = nom;
      for st in select * from jsonb_array_elements(coalesce(j->'standings','[]'::jsonb)) loop
        continue when st->>'type' <> 'TOTAL';
        for r in select * from jsonb_array_elements(coalesce(st->'table','[]'::jsonb)) loop
          insert into public.pro_classement (ligue, groupe, pos, equipe_id, equipe, joues, g, n, p, bp, bc, diff, pts, forme)
          values (nom, coalesce(st->>'group',''), (r->>'position')::int, (r->'team'->>'id')::int,
                  coalesce(r->'team'->>'shortName', r->'team'->>'name'), (r->>'playedGames')::int, (r->>'won')::int, (r->>'draw')::int,
                  (r->>'lost')::int, (r->>'goalsFor')::int, (r->>'goalsAgainst')::int, (r->>'goalDifference')::int, (r->>'points')::int, r->>'form')
          on conflict do nothing;
          n := n + 1;
        end loop;
      end loop;
    exception when others then raise notice 'classement % : %', lg, sqlerrm; end;
    begin
      j := public._pro_get('/competitions/' || lg || '/scorers?limit=10');
      delete from public.pro_buteurs where ligue = nom; i := 0;
      for s in select * from jsonb_array_elements(coalesce(j->'scorers','[]'::jsonb)) loop
        i := i + 1;
        insert into public.pro_buteurs (ligue, rang, joueur, equipe, buts, passes, penaltys)
        values (nom, i, s->'player'->>'name', coalesce(s->'team'->>'shortName', s->'team'->>'name'),
                (s->>'goals')::int, nullif(s->>'assists','')::int, nullif(s->>'penalties','')::int);
        b := b + 1;
      end loop;
    exception when others then raise notice 'buteurs % : %', lg, sqlerrm; end;
  end loop;
  return n || ' lignes de classement, ' || b || ' buteurs';
end; $$;
revoke all on function public.pro_refresh_classements() from public, anon, authenticated;
do $$ begin perform cron.unschedule('footzone-pro-classements'); exception when others then null; end $$;
select cron.schedule('footzone-pro-classements', '22 * * * *', 'select public.pro_refresh_classements()');

-- 2) Pronos des fans : 1 (domicile) / N / 2 (extérieur), modifiable jusqu'au coup d'envoi
create table if not exists public.pronos_fans (
  match_id bigint references public.pro_matchs(id) on delete cascade,
  user_id uuid default auth.uid() references auth.users(id) on delete cascade,
  choix text not null check (choix in ('1','N','2')),
  maj timestamptz default now(),
  primary key (match_id, user_id));
alter table public.pronos_fans enable row level security;
drop policy if exists "pronos lisibles" on public.pronos_fans;
drop policy if exists "mon prono ajout" on public.pronos_fans;
drop policy if exists "mon prono modif" on public.pronos_fans;
create policy "pronos lisibles" on public.pronos_fans for select using (true);
create policy "mon prono ajout" on public.pronos_fans for insert to authenticated
  with check (user_id = auth.uid() and exists (select 1 from public.pro_matchs m where m.id = match_id and m.debut > now()));
create policy "mon prono modif" on public.pronos_fans for update to authenticated
  using (user_id = auth.uid()) with check (user_id = auth.uid() and exists (select 1 from public.pro_matchs m where m.id = match_id and m.debut > now()));
grant select on public.pronos_fans to anon, authenticated;
grant insert, update on public.pronos_fans to authenticated;

-- 3) Premier remplissage
select public.pro_refresh_classements() as classements;
