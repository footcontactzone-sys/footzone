-- FOOTZONE — Concours du Nouvel An (26/12/2026 → 4/01/2027) : lien perso d'invitation + classements
-- À coller dans Supabase > SQL Editor > Run. Sans risque : n'efface rien.

-- 1. Qui a invité qui
alter table public.profiles add column if not exists parrain_id uuid references public.profiles(id) on delete set null;
alter table public.profiles add column if not exists parrain_at timestamptz;
create index if not exists profiles_parrain_idx on public.profiles (parrain_id);

-- Personne ne peut écrire parrain_id à la main (anti-triche) : seulement la fonction fz_set_parrain
create or replace function public.fz_protege_parrain() returns trigger
language plpgsql as $$
begin
  if coalesce(current_setting('fz.parrain_ok', true), '') <> '1' then
    if tg_op = 'INSERT' then
      new.parrain_id := null; new.parrain_at := null;
    elsif new.parrain_id is distinct from old.parrain_id or new.parrain_at is distinct from old.parrain_at then
      new.parrain_id := old.parrain_id; new.parrain_at := old.parrain_at;
    end if;
  end if;
  return new;
end; $$;
drop trigger if exists fz_protege_parrain on public.profiles;
create trigger fz_protege_parrain before insert or update on public.profiles
  for each row execute function public.fz_protege_parrain();

-- 2. Dates du concours
create or replace function public.fz_concours_bornes(out debut timestamptz, out fin timestamptz)
language sql immutable as $$
  select timestamptz '2026-12-26 00:00:00+01', timestamptz '2027-01-05 00:00:00+01';
$$;

-- 3. Relier un nouveau compte à celui qui l'a invité (une seule fois, compte de moins de 7 jours)
create or replace function public.fz_set_parrain(h text) returns boolean
language plpgsql security definer set search_path = public as $$
declare me uuid := auth.uid(); par uuid; cree timestamptz; nom text;
begin
  if me is null or h is null then return false; end if;
  select created_at into cree from auth.users where id = me;
  if cree is null or cree < now() - interval '7 days' then return false; end if;
  if exists (select 1 from profiles where id = me and parrain_id is not null) then return false; end if;
  select id into par from profiles where lower(handle) = lower(trim(h)) and coalesce(is_bot, false) = false;
  if par is null or par = me then return false; end if;
  if exists (select 1 from profiles where id = par and parrain_id = me) then return false; end if;  -- pas d'invitation croisée
  perform set_config('fz.parrain_ok', '1', true);
  update profiles set parrain_id = par, parrain_at = now() where id = me;
  perform set_config('fz.parrain_ok', '', true);
  select pseudo into nom from profiles where id = me;
  insert into notifications (user_id, type, titre, corps)
  values (par, 'concours', '🤝 ' || coalesce(nom, 'Un pote') || ' a rejoint FootZone avec ton lien',
          'Il compte pour le concours dès qu''il joue son 1er match validé. Cale-lui un match.');
  return true;
end; $$;
revoke execute on function public.fz_set_parrain(text) from public, anon;
grant execute on function public.fz_set_parrain(text) to authenticated;

-- 4. Filleuls d'un joueur : validés (inscrits pendant le concours + 1 match validé avant la fin) et en attente
create or replace function public.fz_filleuls(p uuid, out valides int, out en_attente int)
language sql stable security definer set search_path = public as $$
  with b as (select * from fz_concours_bornes()),
  f as (
    select f.id,
           exists (select 1 from match_joueurs mj join matchs m on m.id = mj.match_id, b
                   where mj.user_id = f.id and m.statut = 'joue'
                     and m.debut >= f.parrain_at and m.debut < b.fin) as ok
    from profiles f, b
    where f.parrain_id = p and coalesce(f.is_bot, false) = false
      and f.parrain_at >= b.debut and f.parrain_at < b.fin
  )
  select count(*) filter (where ok)::int, count(*) filter (where not ok)::int from f;
$$;
revoke execute on function public.fz_filleuls(uuid) from public, anon, authenticated;

create or replace function public.fz_mes_filleuls(out valides int, out en_attente int)
language sql stable security definer set search_path = public as $$
  select * from fz_filleuls(auth.uid());
$$;
grant execute on function public.fz_mes_filleuls() to authenticated;

-- 5. Classement des recruteurs (top 30, visible par tous)
create or replace function public.fz_concours_recruteurs()
returns table (id uuid, pseudo text, handle text, avatar_url text, valides int, en_attente int)
language sql stable security definer set search_path = public as $$
  select p.id, p.pseudo, p.handle, p.avatar_url, f.valides, f.en_attente
  from (select distinct parrain_id as pid from profiles, fz_concours_bornes() b
        where parrain_id is not null and parrain_at >= b.debut and parrain_at < b.fin) x
  join profiles p on p.id = x.pid and coalesce(p.is_bot, false) = false
  cross join lateral fz_filleuls(p.id) f
  where f.valides > 0 or f.en_attente > 0
  order by f.valides desc, f.en_attente desc, p.pseudo
  limit 30;
$$;
grant execute on function public.fz_concours_recruteurs() to anon, authenticated;

-- 6. Notifications : lancement (26/12 à 10h) et relance (31/12 à 12h), heure de Paris
create or replace function public.fz_concours_notif(quoi text) returns int
language plpgsql security definer set search_path = public as $$
declare n int; t text; c text;
begin
  if now() < timestamptz '2026-12-25 00:00:00+01' or now() > timestamptz '2027-01-05 00:00:00+01' then return 0; end if;
  if quoi = 'lancement' then
    t := '👕 Concours : 2 maillots à gagner';
    c := 'Jusqu''au 4 janvier : invite tes potes avec ton lien ou joue le plus de matchs. Le maillot du club de ton choix pour les 2 gagnants.';
  else
    t := '⏳ Concours : plus que 4 jours';
    c := 'Le classement bouge : un match validé ou un pote invité peut tout changer. Fin le 4 janvier à minuit.';
  end if;
  insert into notifications (user_id, type, titre, corps)
  select p.id, 'concours', t, c from profiles p
  where coalesce(p.is_bot, false) = false
    and not exists (select 1 from notifications x where x.user_id = p.id and x.type = 'concours' and x.titre = t);
  get diagnostics n = row_count;
  return n;
end; $$;
revoke execute on function public.fz_concours_notif(text) from public, anon, authenticated;

select cron.unschedule('footzone-concours-lancement') where exists (select 1 from cron.job where jobname = 'footzone-concours-lancement');
select cron.schedule('footzone-concours-lancement', '0 9 26 12 *', $$select public.fz_concours_notif('lancement')$$);
select cron.unschedule('footzone-concours-relance') where exists (select 1 from cron.job where jobname = 'footzone-concours-relance');
select cron.schedule('footzone-concours-relance', '0 11 31 12 *', $$select public.fz_concours_notif('relance')$$);

-- 7. Nouveauté affichée dans l'appli
insert into public.fz_nouveautes (cle, titre, corps, onglet)
values ('concours-nouvel-an', 'Concours du Nouvel An 👕',
        'Du 26 décembre au 4 janvier, 2 maillots à gagner : un pour celui qui fait venir le plus de potes avec son lien, un pour le joueur le plus actif. Tout est dans ClassementZone.',
        'classements')
on conflict (cle) do nothing;

-- Vérification : doit afficher 2 lignes (les 2 notifications programmées)
select jobname, schedule from cron.job where jobname like 'footzone-concours%';
