-- FOOTZONE — Ligues de pronos entre potes (ZoneTribune)
-- 1 point par bon prono 1 / N / 2. À coller dans Supabase > SQL Editor > Run. Sans risque : n'efface rien.

create table if not exists public.ligues_pronos (
  id uuid primary key default gen_random_uuid(),
  nom text not null check (char_length(nom) between 2 and 40),
  code text unique not null default upper(substr(md5(random()::text), 1, 6)),
  owner uuid default auth.uid() references auth.users(id) on delete cascade,
  created_at timestamptz default now());
create table if not exists public.ligue_membres (
  ligue_id uuid references public.ligues_pronos(id) on delete cascade,
  user_id uuid default auth.uid() references auth.users(id) on delete cascade,
  joined_at timestamptz default now(),
  primary key (ligue_id, user_id));
alter table public.ligues_pronos enable row level security;
alter table public.ligue_membres enable row level security;

create or replace function public.fz_est_membre(l uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.ligue_membres where ligue_id = l and user_id = auth.uid()) $$;

drop policy if exists "mes ligues" on public.ligues_pronos;
drop policy if exists "creer ligue" on public.ligues_pronos;
drop policy if exists "renommer ligue" on public.ligues_pronos;
drop policy if exists "supprimer ligue" on public.ligues_pronos;
drop policy if exists "membres visibles" on public.ligue_membres;
drop policy if exists "quitter ligue" on public.ligue_membres;
create policy "mes ligues" on public.ligues_pronos for select to authenticated using (owner = auth.uid() or public.fz_est_membre(id));
create policy "creer ligue" on public.ligues_pronos for insert to authenticated with check (owner = auth.uid());
create policy "renommer ligue" on public.ligues_pronos for update to authenticated using (owner = auth.uid()) with check (owner = auth.uid());
create policy "supprimer ligue" on public.ligues_pronos for delete to authenticated using (owner = auth.uid());
create policy "membres visibles" on public.ligue_membres for select to authenticated using (public.fz_est_membre(ligue_id));
create policy "quitter ligue" on public.ligue_membres for delete to authenticated using (user_id = auth.uid());
grant select, insert, update, delete on public.ligues_pronos to authenticated;
grant select, delete on public.ligue_membres to authenticated;

-- Le créateur entre automatiquement dans sa ligue
create or replace function public.fz_ligue_owner_membre() returns trigger
language plpgsql security definer set search_path = public as $$
begin insert into public.ligue_membres (ligue_id, user_id) values (new.id, new.owner) on conflict do nothing; return new; end; $$;
drop trigger if exists ligue_owner_membre on public.ligues_pronos;
create trigger ligue_owner_membre after insert on public.ligues_pronos for each row execute function public.fz_ligue_owner_membre();

-- Rejoindre avec le code (ou le lien) d'invitation
create or replace function public.rejoindre_ligue(c text) returns uuid
language plpgsql security definer set search_path = public as $$
declare l uuid;
begin
  if auth.uid() is null then raise exception 'connexion requise'; end if;
  select id into l from public.ligues_pronos where code = upper(trim(c));
  if l is null then raise exception 'code inconnu'; end if;
  if (select count(*) from public.ligue_membres where ligue_id = l) >= 200 then raise exception 'ligue pleine'; end if;
  insert into public.ligue_membres (ligue_id, user_id) values (l, auth.uid()) on conflict do nothing;
  return l;
end; $$;
grant execute on function public.rejoindre_ligue(text) to authenticated;

-- Points : 1 par bon prono sur un match terminé. Classement d'une ligue (ou de tout FootZone si l est null)
create or replace function public.classement_pronos(l uuid default null, depuis timestamptz default null)
returns table (user_id uuid, pseudo text, handle text, avatar_url text, points bigint, pronos bigint)
language plpgsql stable security definer set search_path = public as $$
begin
  if l is not null and not public.fz_est_membre(l) then raise exception 'pas membre de cette ligue'; end if;
  return query
  select p.id, p.pseudo, p.handle, p.avatar_url,
         count(*) filter (where f.choix = case when m.buts_dom > m.buts_ext then '1' when m.buts_dom < m.buts_ext then '2' else 'N' end) as points,
         count(f.match_id) as pronos
  from public.pronos_fans f
  join public.pro_matchs m on m.id = f.match_id and m.statut = 'FT' and m.buts_dom is not null
  join public.profiles p on p.id = f.user_id
  where (l is null or f.user_id in (select lm.user_id from public.ligue_membres lm where lm.ligue_id = l))
    and (depuis is null or m.debut >= depuis)
    and coalesce(p.is_bot, false) = false
  group by p.id, p.pseudo, p.handle, p.avatar_url
  order by points desc, pronos asc
  limit 100;
end; $$;
grant execute on function public.classement_pronos(uuid, timestamptz) to anon, authenticated;
