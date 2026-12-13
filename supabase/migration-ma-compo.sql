-- FOOTZONE — « Ma compo » + « La compo des fans » (ZoneTribune)
-- Effectifs des clubs via football-data.org (même clé que ZoneTribune, déjà enregistrée). À coller dans Supabase > SQL Editor > Run.

-- 1) Effectifs des clubs (rafraîchis 1 fois par semaine par équipe)
create table if not exists public.pro_effectifs (equipe_id int primary key, equipe text, joueurs jsonb, maj timestamptz default now());
alter table public.pro_effectifs enable row level security;
drop policy if exists "effectifs lisibles" on public.pro_effectifs;
create policy "effectifs lisibles" on public.pro_effectifs for select using (true);
grant select on public.pro_effectifs to anon, authenticated;

create or replace function public.pro_refresh_effectifs() returns text
language plpgsql security definer set search_path = public as $$
declare t record; j jsonb; n int := 0;
begin
  for t in
    select e.id from (select dom_id id, debut from public.pro_matchs union select ext_id, debut from public.pro_matchs) e
    left join public.pro_effectifs p on p.equipe_id = e.id
    where e.id is not null and e.debut between now() - interval '1 day' and now() + interval '8 days'
      and (p.maj is null or p.maj < now() - interval '7 days')
    group by e.id order by min(e.debut) limit 6
  loop
    j := public._pro_get('/teams/' || t.id);
    insert into public.pro_effectifs (equipe_id, equipe, joueurs, maj)
    values (t.id, coalesce(j->>'shortName', j->>'name'),
            (select coalesce(jsonb_agg(jsonb_build_object('id', x->'id', 'name', x->>'name', 'pos', x->>'position', 'num', x->'shirtNumber')), '[]') from jsonb_array_elements(coalesce(j->'squad','[]'::jsonb)) x),
            now())
    on conflict (equipe_id) do update set equipe = excluded.equipe, joueurs = excluded.joueurs, maj = now();
    n := n + 1;
  end loop;
  return n || ' effectifs à jour';
end; $$;
revoke all on function public.pro_refresh_effectifs() from public, anon, authenticated;
do $$ begin perform cron.unschedule('footzone-pro-effectifs'); exception when others then null; end $$;
select cron.schedule('footzone-pro-effectifs', '7,37 * * * *', 'select public.pro_refresh_effectifs()');

-- 2) Les compos des joueurs FootZone (une par match et par équipe, modifiable jusqu'au coup d'envoi)
create table if not exists public.compos_fans (
  match_id bigint references public.pro_matchs(id) on delete cascade,
  equipe_id int,
  user_id uuid default auth.uid() references auth.users(id) on delete cascade,
  formation text not null,
  joueurs jsonb not null,           -- [{slot, id, name}] x 11
  maj timestamptz default now(),
  primary key (match_id, equipe_id, user_id)
);
alter table public.compos_fans enable row level security;
drop policy if exists "compos lisibles" on public.compos_fans;
drop policy if exists "ma compo ajout" on public.compos_fans;
drop policy if exists "ma compo modif" on public.compos_fans;
drop policy if exists "ma compo suppr" on public.compos_fans;
create policy "compos lisibles" on public.compos_fans for select using (true);
create policy "ma compo ajout" on public.compos_fans for insert to authenticated
  with check (user_id = auth.uid() and jsonb_array_length(joueurs) = 11
              and exists (select 1 from public.pro_matchs m where m.id = match_id and m.debut > now() and equipe_id in (m.dom_id, m.ext_id)));
create policy "ma compo modif" on public.compos_fans for update to authenticated
  using (user_id = auth.uid())
  with check (user_id = auth.uid() and jsonb_array_length(joueurs) = 11
              and exists (select 1 from public.pro_matchs m where m.id = match_id and m.debut > now() and equipe_id in (m.dom_id, m.ext_id)));
create policy "ma compo suppr" on public.compos_fans for delete to authenticated using (user_id = auth.uid());
grant select on public.compos_fans to anon, authenticated;
grant insert, update, delete on public.compos_fans to authenticated;

-- 3) Premier remplissage des effectifs (6 équipes maintenant, la suite toutes les 30 min)
select public.pro_refresh_effectifs() as effectifs;
