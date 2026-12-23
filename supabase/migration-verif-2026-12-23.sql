-- FOOTZONE — Vérif du 23 décembre 2026
-- À coller dans Supabase > SQL Editor > Run AVANT le 26 décembre 10h (lancement du concours). N'efface rien, aucune clé à mettre.
-- Concours : depuis les paliers (1 maillot dès 10 participants, 2 dès 20), la notif de lancement du 26/12
-- promettait encore « 2 maillots à gagner … pour les 2 gagnants » sans condition. On aligne le texte sur le règlement.
-- Même chose pour la ligne « Quoi de neuf » du concours (simple mise à jour : aucune nouvelle notif envoyée).

create or replace function public.fz_concours_notif(quoi text) returns int
language plpgsql security definer set search_path = public as $$
declare n int; t text; c text;
begin
  if now() < timestamptz '2026-12-25 00:00:00+01' or now() > timestamptz '2027-01-05 00:00:00+01' then return 0; end if;
  if quoi = 'lancement' then
    t := '👕 Concours : jusqu''à 2 maillots à gagner';
    c := 'Jusqu''au 4 janvier : invite tes potes avec ton lien ou joue le plus de matchs. 1 maillot débloqué dès 10 participants, 2 dès 20.';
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

update public.fz_nouveautes
set corps = 'Du 26 décembre au 4 janvier, jusqu''à 2 maillots à gagner (1 dès 10 participants, 2 dès 20) : un pour celui qui fait venir le plus de potes avec son lien, un pour le joueur le plus actif. Tout est dans ClassementZone.'
where cle = 'concours-nouvel-an';
