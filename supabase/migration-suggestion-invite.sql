-- FOOTZONE — Suggestion « Invite tes potes » (notification chaque semaine)
-- À coller dans Supabase > SQL Editor > Run. Sans risque : n'efface rien.

create or replace function public.fz_suggestion_invite() returns int
language plpgsql security definer set search_path = public as $$
declare n int;
begin
  insert into public.notifications (user_id, type, titre, corps)
  select p.id, 'invite',
         'Il te manque des joueurs ? 👀',
         'Invite tes potes sur FootZone : un lien, et ils sont dans ton match en 10 secondes. Pas besoin de télécharger.'
  from public.profiles p
  where coalesce(p.is_bot, false) = false
    and not exists (select 1 from public.notifications x
                    where x.user_id = p.id and x.type = 'invite'
                      and x.created_at > now() - interval '6 days');
  get diagnostics n = row_count;
  return n;
end; $$;
revoke execute on function public.fz_suggestion_invite() from public, anon, authenticated;

-- Chaque mercredi à 17h (heure de Paris, 16h UTC en hiver)
select cron.unschedule('footzone-invite') where exists (select 1 from cron.job where jobname = 'footzone-invite');
select cron.schedule('footzone-invite', '0 16 * * 3', $$select public.fz_suggestion_invite()$$);

-- Envoi tout de suite (affiche le nombre de joueurs prévenus)
select public.fz_suggestion_invite() as joueurs_prevenus;
