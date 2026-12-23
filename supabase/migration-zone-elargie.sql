-- FOOTZONE — Zone élargie : les joueurs sont prévenus des matchs de leur département (ou de toute l'Île-de-France), plus seulement de leur ville
-- Pourquoi : la plus grosse ville a 6 joueurs. Un match à Aubervilliers n'était annoncé ni à Paris, ni à Colombes, ni à Noisy-le-Sec.
-- Prévient aussi les joueurs inscrits quand un match est annulé.
-- À coller dans Supabase > SQL Editor > Run (après la fusion de la PR). N'efface rien.

-- 1) Même zone = même ville, ou même département, ou deux départements d'Île-de-France
create or replace function public.fz_meme_zone(v1 text, d1 text, v2 text, d2 text) returns boolean
language sql immutable as $$
  select coalesce(lower(v1) = lower(v2) and (d1 is null or d2 is null or d1 = d2), false)
      or coalesce(d1 = d2, false)
      or coalesce(d1 in ('75','77','78','91','92','93','94','95') and d2 in ('75','77','78','91','92','93','94','95'), false);
$$;

-- 2) Dès qu'un match est créé : notif aux joueurs de la zone (réglage « Nouveaux matchs autour de moi », 1 toutes les 6 h au maximum)
create or replace function public.fz_match_autour() returns trigger
language plpgsql security definer set search_path = public as $$
declare t record; quand text; manque int;
begin
  if coalesce(new.statut, 'ouvert') <> 'ouvert' or new.debut < now() or new.debut > now() + interval '8 days' then return new; end if;
  if exists (select 1 from profiles where id = new.created_by and is_bot) then return new; end if;
  select nom, ville, departement, type into t from terrains where id = new.terrain_id;
  if not found or coalesce(t.type, '') = 'club' then return new; end if;
  quand := case when (new.debut at time zone 'Europe/Paris')::date = (now() at time zone 'Europe/Paris')::date then 'Aujourd''hui'
                when (new.debut at time zone 'Europe/Paris')::date = (now() at time zone 'Europe/Paris')::date + 1 then 'Demain'
                else (array['Dimanche','Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi'])[extract(dow from new.debut at time zone 'Europe/Paris')::int + 1] end
           || ' à ' || replace(to_char(new.debut at time zone 'Europe/Paris', 'FMHH24"h"MI'), 'h00', 'h');
  manque := greatest(coalesce(new.places, 10) - 1, 1);
  insert into notifications (user_id, type, titre, corps, match_id, terrain_id)
  select p.id, 'nouveau_match',
         case when lower(p.ville) = lower(t.ville) then '⚽ Nouveau match à ' || t.ville else '⚽ Match à ' || coalesce(t.ville, 'côté') || ', pas loin de chez toi' end,
         quand || ' · ' || coalesce(t.nom, 'Un city') || ' · il manque ' || manque || ' joueur' || case when manque > 1 then 's' else '' end || '. Rejoins en 1 clic.',
         new.id, new.terrain_id
  from profiles p
  where coalesce(p.is_bot, false) = false and p.id is distinct from new.created_by
    and coalesce(p.notif_matchs_ville, true)
    and fz_meme_zone(t.ville, t.departement, p.ville, p.departement)
    and not exists (select 1 from notifications x where x.user_id = p.id
                    and (x.match_id = new.id or (x.type = 'nouveau_match' and x.created_at > now() - interval '6 hours')));
  return new;
exception when others then
  return new;   -- une notif ratée ne doit jamais empêcher de créer un match
end; $$;
revoke execute on function public.fz_match_autour() from public, anon, authenticated;
-- « zz » : passe après la notif de ville qui existe déjà, pour ne jamais prévenir deux fois
drop trigger if exists zz_match_autour on public.matchs;
create trigger zz_match_autour after insert on public.matchs for each row execute function public.fz_match_autour();

-- 3) Matchs proposés (mer, ven, sam, dim) : même règle de zone, la ville du joueur d'abord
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

  -- a) un match est déjà ouvert dans sa zone aujourd'hui (sa ville d'abord) → on lui propose de le rejoindre
  insert into public.notifications (user_id, type, titre, corps, match_id, terrain_id)
  select distinct on (p.id) p.id, 'jouer',
         '⚽ ' || moment || ' à ' || t.ville || ' : il manque ' || (m.places - coalesce(j.nb, 0)) || ' joueur' || case when m.places - coalesce(j.nb, 0) > 1 then 's' else '' end,
         coalesce(t.nom, 'Un city') || ' à ' || replace(to_char(m.debut at time zone 'Europe/Paris', 'FMHH24"h"MI'), 'h00', 'h') || '. Rejoins-les en 1 clic et ramène un pote.',
         m.id, m.terrain_id
  from public.profiles p
  join public.terrains t on public.fz_meme_zone(t.ville, t.departement, p.ville, p.departement) and coalesce(t.type, '') <> 'club'
  join public.matchs m on m.terrain_id = t.id
  left join lateral (select count(*) nb from public.match_joueurs mj where mj.match_id = m.id) j on true
  where coalesce(p.is_bot, false) = false and coalesce(p.notif_propositions, true) and (p.ville is not null or p.departement is not null)
    and m.debut between debut_jour + interval '1 hour' and fin_jour
    and coalesce(m.statut, '') not in ('annule', 'joue', 'conteste')
    and m.places > coalesce(j.nb, 0)
    and not exists (select 1 from public.match_joueurs mj where mj.user_id = p.id
                    and mj.match_id in (select id from public.matchs where debut between debut_jour and fin_jour))
    and not exists (select 1 from public.notifications x where x.user_id = p.id and x.type = 'jouer' and x.created_at > now() - interval '20 hours')
  order by p.id, (lower(t.ville) = lower(p.ville)) desc, m.debut;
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

-- 4) « Chaud ce soir » : notif de groupe dès 4 joueurs dans la zone (avant : 6 dans la même ville), puis à 8, 12…
create or replace function public.fz_chauds_alerte() returns trigger
language plpgsql security definer set search_path = public as $$
declare n int;
begin
  select count(*) into n from public.chauds c join public.profiles p on p.id = c.user_id
   where public.fz_meme_zone(c.ville, c.departement, new.ville, new.departement) and c.jusqu_a > now() and coalesce(p.is_bot, false) = false;
  if n >= 4 and n % 4 = 0 then
    insert into public.notifications (user_id, type, titre, corps)
    select c.user_id, 'jouer', '🔥 ' || n || ' joueurs chauds près de chez toi ce soir',
           'Vous êtes assez pour un match. Choisis un city et crée le match, ils n''attendent que ça ⚽'
    from public.chauds c
    where public.fz_meme_zone(c.ville, c.departement, new.ville, new.departement) and c.jusqu_a > now()
      and not exists (select 1 from public.notifications x where x.user_id = c.user_id and x.type = 'jouer'
                      and x.titre like '🔥%' and x.created_at > now() - interval '6 hours');
  end if;
  return new;
end; $$;

-- 5) Match annulé : les joueurs inscrits sont prévenus (personne ne se déplace pour rien)
create or replace function public.fz_match_annule() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if new.statut = 'annule' and coalesce(old.statut, '') <> 'annule' and new.debut > now() - interval '1 hour' then
    insert into notifications (user_id, type, titre, corps, match_id, terrain_id)
    select mj.user_id, 'rappel', '❌ Match annulé : ' || coalesce(t.nom, 'ton terrain'),
           'Le match du ' || to_char(new.debut at time zone 'Europe/Paris', 'DD/MM à HH24"h"MI') || ' n''aura pas lieu, ne te déplace pas. Regarde les autres matchs sur la carte.',
           new.id, new.terrain_id
    from match_joueurs mj left join terrains t on t.id = new.terrain_id
    where mj.match_id = new.id and mj.user_id is distinct from new.created_by
      and not exists (select 1 from notifications x where x.user_id = mj.user_id and x.match_id = new.id and x.titre ilike '%annul%');
  end if;
  return new;
exception when others then
  return new;
end; $$;
revoke execute on function public.fz_match_annule() from public, anon, authenticated;
drop trigger if exists zz_match_annule on public.matchs;
create trigger zz_match_annule after update of statut on public.matchs for each row execute function public.fz_match_annule();

-- 6) Annonce dans « Quoi de neuf » : une seule notif pour toutes les nouveautés
insert into public.fz_nouveautes (cle, titre, corps, onglet)
values ('zone-elargie', 'Les matchs autour de toi ⚽',
        'Nouveau bouton ballon sur la carte : les matchs à venir, en cours, passés ou annulés, et qui les a lancés. FootZone te prévient aussi des matchs de tout ton département, ou de toute l''Île-de-France si tu y joues. Vérifie que ta ville est dans ton profil.',
        'carte')
on conflict (cle) do nothing;

-- Vérification : joueurs joignables par zone (sans les bots)
select case when departement in ('75','77','78','91','92','93','94','95') then 'Île-de-France' else coalesce(departement, 'sans ville') end as zone, count(*) as joueurs
from public.profiles where coalesce(is_bot, false) = false group by 1 order by 2 desc limit 10;
