-- FOOTZONE — Notif automatique à chaque nouvelle fonctionnalité + page « Quoi de neuf »
-- À coller dans Supabase > SQL Editor > Run. Sans risque : n'efface rien.
-- Ensuite, chaque nouveauté = une ligne dans fz_nouveautes (les prochains fichiers SQL l'ajoutent tout seuls) :
-- la notif part automatiquement à tous les joueurs.

create table if not exists public.fz_nouveautes (
  id bigint generated always as identity primary key,
  cle text unique not null,           -- identifiant unique de la nouveauté (évite les doublons)
  titre text not null,
  corps text not null,
  onglet text,                        -- onglet à ouvrir au clic (carte, tribune, profil…)
  created_at timestamptz default now());
alter table public.fz_nouveautes enable row level security;
drop policy if exists "nouveautes lisibles" on public.fz_nouveautes;
create policy "nouveautes lisibles" on public.fz_nouveautes for select using (true);
grant select on public.fz_nouveautes to anon, authenticated;

create or replace function public.fz_nouveaute_notif() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into public.notifications (user_id, type, titre, corps)
  select p.id, 'nouveaute', new.titre, new.corps
  from public.profiles p
  where coalesce(p.is_bot, false) = false;
  return new;
end; $$;
drop trigger if exists nouveaute_notif on public.fz_nouveautes;
create trigger nouveaute_notif after insert on public.fz_nouveautes for each row execute function public.fz_nouveaute_notif();

-- 1re annonce : les nouveautés du 13 décembre
insert into public.fz_nouveautes (cle, titre, corps, onglet) values
  ('2026-12-13-nouveautes', '🆕 Nouveau sur FootZone 🔥',
   '🔥 Chaud ce soir : dis que t''es dispo, à 6 dans ta ville tout le monde est prévenu. 🏆 Ligues de pronos entre potes. 🃏 Ta carte joueur à partager en story.', 'carte')
on conflict (cle) do nothing;

select count(*) as joueurs_prevenus from public.notifications where type = 'nouveaute' and created_at > now() - interval '5 minutes';
