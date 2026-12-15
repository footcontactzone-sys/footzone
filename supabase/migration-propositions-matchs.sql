-- FOOTZONE — Propositions de matchs au city : mercredi, vendredi, samedi, dimanche
-- À coller dans Supabase > SQL Editor > Run (après la fusion de la PR). N'efface rien.
-- Mercredi et vendredi à 12h (pour jouer le soir), samedi et dimanche à 10h (pour jouer l'aprèm), heure de Paris.
-- S'il y a déjà un match ouvert dans la ville du joueur ce jour-là, on le lui propose (il manque X joueurs).
-- Sinon on lui propose de lancer un match sur le city le plus actif de sa ville, à l'heure où les gens jouent le plus.

-- 1) Réglage : le joueur peut couper ces propositions
alter table public.profiles add column if not exists notif_propositions boolean default true;
alter table public.notifications add column if not exists terrain_id uuid;

-- 2) L'heure où le public joue le plus ce jour-là (d'après les vrais matchs FootZone, sinon heure par défaut)
create or replace function public.fz_heure_creneau(jour int) returns time
language sql stable security definer set search_path = public as $$
  select coalesce(
    (select make_time(h::int, 0, 0) from (
       select extract(hour from m.debut at time zone 'Europe/Paris') h, count(*) n
       from public.matchs m
       where extract(isodow from m.debut at time zone 'Europe/Paris') = jour
         and m.debut > now() - interval '120 days' and coalesce(m.statut, '') <> 'annule'
       group by 1 order by 2 desc, 1 limit 1) x
     where x.n >= 4 and (case when jour in (6, 7) then x.h between 10 and 19 else x.h between 17 and 21 end)),
    case jour when 3 then time '18:30' when 5 then time '19:00' else time '15:00' end);
$$;

-- 3) L'envoi (lancé toutes les heures, n'envoie qu'au bon moment)
create or replace function public.fz_propositions_matchs() returns int
language plpgsql security definer set search_path = public as $$
declare loc timestamp := now() at time zone 'Europe/Paris';
        jour int := extract(isodow from loc); h int := extract(hour from loc);
        cren time; moment text; hcren text; libjour text; n int := 0; k int;
        debut_jour timestamptz; fin_jour timestamptz;
begin
  if not ((jour in (3, 5) and h = 12) or (jour in (6, 7) and h = 10)) then return 0; end if;
  cren := public.fz_heure_creneau(jour);
  moment := case when jour in (3, 5) then 'Ce soir' else 'Cet aprèm' end;
  hcren := replace(to_char(cren, 'FMHH24"h"MI'), 'h00', 'h');
  libjour := case jour when 3 then 'Mercredi soir' when 5 then 'Vendredi soir' when 6 then 'Samedi aprèm' else 'Dimanche aprèm' end;
  debut_jour := now();
  fin_jour := (date_trunc('day', loc) + interval '1 day') at time zone 'Europe/Paris';

  -- a) un match est déjà ouvert dans sa ville aujourd'hui → on lui propose de le rejoindre
  insert into public.notifications (user_id, type, titre, corps, match_id, terrain_id)
  select distinct on (p.id) p.id, 'jouer',
         '⚽ ' || moment || ' à ' || t.ville || ' : il manque ' || (m.places - coalesce(j.nb, 0)) || ' joueur' || case when m.places - coalesce(j.nb, 0) > 1 then 's' else '' end,
         coalesce(t.nom, 'Un city') || ' à ' || replace(to_char(m.debut at time zone 'Europe/Paris', 'FMHH24"h"MI'), 'h00', 'h') || '. Rejoins-les en 1 clic et ramène un pote.',
         m.id, m.terrain_id
  from public.profiles p
  join public.terrains t on lower(t.ville) = lower(p.ville) and coalesce(t.type, '') <> 'club'
  join public.matchs m on m.terrain_id = t.id
  left join lateral (select count(*) nb from public.match_joueurs mj where mj.match_id = m.id) j on true
  where coalesce(p.is_bot, false) = false and coalesce(p.notif_propositions, true) and p.ville is not null
    and m.debut between debut_jour + interval '1 hour' and fin_jour
    and coalesce(m.statut, '') not in ('annule', 'joue', 'conteste')
    and m.places > coalesce(j.nb, 0)
    and not exists (select 1 from public.match_joueurs mj where mj.user_id = p.id
                    and mj.match_id in (select id from public.matchs where debut between debut_jour and fin_jour))
    and not exists (select 1 from public.notifications x where x.user_id = p.id and x.type = 'jouer' and x.created_at > now() - interval '20 hours')
  order by p.id, m.debut;
  get diagnostics k = row_count; n := n + k;

  -- b) sinon → on lui propose de lancer un match sur le city le plus actif de sa ville
  insert into public.notifications (user_id, type, titre, corps, terrain_id)
  select p.id, 'jouer',
         libjour || ' : city à ' || hcren || ' ? ⚽',
         case when tt.id is not null
              then 'Lance un match à ' || tt.nom || ' et envoie le lien à tes potes : ils te rejoignent en 10 secondes.'
              else 'Choisis un city près de chez toi, crée le match et envoie le lien à tes potes : ils te rejoignent en 10 secondes.' end,
         tt.id
  from public.profiles p
  left join lateral (
    select t.id, t.nom from public.terrains t
    left join public.matchs m on m.terrain_id = t.id and m.debut > now() - interval '180 days'
    where p.ville is not null and lower(t.ville) = lower(p.ville) and coalesce(t.type, '') <> 'club'
    group by t.id, t.nom order by count(m.id) desc, t.id limit 1) tt on true
  where coalesce(p.is_bot, false) = false and coalesce(p.notif_propositions, true)
    and not exists (select 1 from public.match_joueurs mj where mj.user_id = p.id
                    and mj.match_id in (select id from public.matchs where debut between debut_jour and fin_jour))
    and not exists (select 1 from public.notifications x where x.user_id = p.id and x.type = 'jouer' and x.created_at > now() - interval '20 hours');
  get diagnostics k = row_count; n := n + k;
  return n;
end; $$;
revoke execute on function public.fz_propositions_matchs() from public, anon, authenticated;
revoke execute on function public.fz_heure_creneau(int) from public, anon, authenticated;

-- 4) Planification : toutes les heures (la fonction n'envoie que mer/ven 12h et sam/dim 10h, heure de Paris)
select cron.unschedule('footzone-propositions') where exists (select 1 from cron.job where jobname = 'footzone-propositions');
select cron.schedule('footzone-propositions', '3 * * * *', $$select public.fz_propositions_matchs()$$);
-- L'ancienne relance du vendredi 17h est remplacée par celle-ci
select cron.unschedule('footzone-jouer') where exists (select 1 from cron.job where jobname = 'footzone-jouer');
-- L'invitation « invite tes potes » passe du mercredi au mardi 17h (pas 2 relances le même jour)
select cron.unschedule('footzone-invite') where exists (select 1 from cron.job where jobname = 'footzone-invite');
select cron.schedule('footzone-invite', '0 16 * * 2', $$select public.fz_suggestion_invite()$$);

-- 5) Annonce dans « Quoi de neuf »
insert into public.fz_nouveautes (cle, titre, corps, onglet)
values ('propositions-matchs', 'Des matchs proposés pour toi ⚽',
        'Mercredi, vendredi, samedi et dimanche, FootZone te propose un match au city dans ta ville, à l''heure où tout le monde joue. Tu peux couper ça dans Réglages des notifications.',
        'carte')
on conflict (cle) do nothing;

-- Vérification : les heures proposées (mercredi, vendredi, samedi, dimanche)
select public.fz_heure_creneau(3) as mercredi, public.fz_heure_creneau(5) as vendredi,
       public.fz_heure_creneau(6) as samedi, public.fz_heure_creneau(7) as dimanche;
