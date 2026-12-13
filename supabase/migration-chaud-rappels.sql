-- FOOTZONE — « Chaud ce soir 🔥 » + rappels automatiques de match
-- À coller dans Supabase > SQL Editor > Run. Sans risque : n'efface rien d'existant.

-- 1) Les joueurs « chauds » pour jouer aujourd'hui (par ville, jamais de position GPS)
create table if not exists public.chauds (
  user_id uuid primary key default auth.uid() references auth.users(id) on delete cascade,
  ville text not null,
  departement text,
  jusqu_a timestamptz not null,
  created_at timestamptz default now());
create index if not exists chauds_ville_idx on public.chauds (lower(ville), jusqu_a);
alter table public.chauds enable row level security;
drop policy if exists "chauds lisibles" on public.chauds;
drop policy if exists "je suis chaud" on public.chauds;
drop policy if exists "je change" on public.chauds;
drop policy if exists "je ne suis plus chaud" on public.chauds;
create policy "chauds lisibles" on public.chauds for select to authenticated using (jusqu_a > now());
create policy "je suis chaud" on public.chauds for insert to authenticated
  with check (user_id = auth.uid() and jusqu_a <= now() + interval '24 hours');
create policy "je change" on public.chauds for update to authenticated
  using (user_id = auth.uid()) with check (user_id = auth.uid() and jusqu_a <= now() + interval '24 hours');
create policy "je ne suis plus chaud" on public.chauds for delete to authenticated using (user_id = auth.uid());
grant select, insert, update, delete on public.chauds to authenticated;

-- Dès qu'il y a 6 chauds (puis 10, 14…) dans la même ville : notif à tous les chauds de la ville (une fois toutes les 6 h max)
create or replace function public.fz_chauds_alerte() returns trigger
language plpgsql security definer set search_path = public as $$
declare n int;
begin
  select count(*) into n from public.chauds c join public.profiles p on p.id = c.user_id
   where lower(c.ville) = lower(new.ville) and c.jusqu_a > now() and coalesce(p.is_bot, false) = false;
  if n >= 6 and (n - 6) % 4 = 0 then
    insert into public.notifications (user_id, type, titre, corps)
    select c.user_id, 'jouer', '🔥 ' || n || ' joueurs chauds à ' || new.ville || ' ce soir',
           'Vous êtes assez pour un match. Choisis un city et crée le match, ils n''attendent que ça ⚽'
    from public.chauds c
    where lower(c.ville) = lower(new.ville) and c.jusqu_a > now()
      and not exists (select 1 from public.notifications x where x.user_id = c.user_id and x.type = 'jouer'
                      and x.titre like '🔥%' and x.created_at > now() - interval '6 hours');
  end if;
  return new;
end; $$;
drop trigger if exists chauds_alerte on public.chauds;
create trigger chauds_alerte after insert or update on public.chauds for each row execute function public.fz_chauds_alerte();

-- 2) Rappels automatiques : la veille, 1 h avant, et le lendemain pour valider le score
create or replace function public.fz_rappels_matchs() returns int
language plpgsql security definer set search_path = public as $$
declare n int := 0; k int;
begin
  -- la veille (match dans 23 à 25 h)
  insert into public.notifications (user_id, type, titre, corps, match_id)
  select j.user_id, 'rappel', 'Demain ' || to_char(m.debut at time zone 'Europe/Paris', 'HH24"h"MI') || ' : match à ' || coalesce(t.nom, 'ton terrain') || ' ⚽',
         'Tu es dans le match. Un empêchement ? Préviens maintenant, pas 10 min avant 🙏', m.id
  from public.matchs m join public.match_joueurs j on j.match_id = m.id left join public.terrains t on t.id = m.terrain_id
  where m.debut between now() + interval '23 hours' and now() + interval '25 hours'
    and coalesce(m.statut, '') not in ('annule', 'joue', 'conteste')
    and not exists (select 1 from public.notifications x where x.user_id = j.user_id and x.match_id = m.id and x.type = 'rappel' and x.titre like 'Demain%');
  get diagnostics k = row_count; n := n + k;
  -- 1 h avant
  insert into public.notifications (user_id, type, titre, corps, match_id)
  select j.user_id, 'rappel', 'Dans 1 h : match à ' || coalesce(t.nom, 'ton terrain') || ' 🔥',
         'Prends tes crampons… et qui ramène le ballon ? 👀', m.id
  from public.matchs m join public.match_joueurs j on j.match_id = m.id left join public.terrains t on t.id = m.terrain_id
  where m.debut between now() + interval '40 minutes' and now() + interval '80 minutes'
    and coalesce(m.statut, '') not in ('annule', 'joue', 'conteste')
    and not exists (select 1 from public.notifications x where x.user_id = j.user_id and x.match_id = m.id and x.type = 'rappel' and x.titre like 'Dans 1 h%');
  get diagnostics k = row_count; n := n + k;
  -- le lendemain : valider le score
  insert into public.notifications (user_id, type, titre, corps, match_id)
  select j.user_id, 'saisir', 'Alors, ce match ? Valide le score ✅',
         'Score, buts et passes : valide-les pour gagner tes points au classement.', m.id
  from public.matchs m join public.match_joueurs j on j.match_id = m.id
  where m.debut between now() - interval '30 hours' and now() - interval '3 hours'
    and coalesce(m.statut, '') not in ('annule', 'joue', 'conteste')
    and not exists (select 1 from public.notifications x where x.user_id = j.user_id and x.match_id = m.id and x.type = 'saisir'
                    and x.created_at > m.debut);
  get diagnostics k = row_count; n := n + k;
  return n;
end; $$;
revoke execute on function public.fz_rappels_matchs() from public, anon, authenticated;
select cron.unschedule('footzone-rappels') where exists (select 1 from cron.job where jobname = 'footzone-rappels');
select cron.schedule('footzone-rappels', '*/20 * * * *', $$select public.fz_rappels_matchs()$$);

-- Vérification : nombre de rappels envoyés maintenant
select public.fz_rappels_matchs() as rappels_envoyes;
