-- FOOTZONE — Notifs communauté : fête des 100 + « envie de jouer ? » chaque semaine
-- À coller dans Supabase > SQL Editor > Run (après la fusion de la PR). N'efface rien.

-- 1) Une seule fois : on fête les 100 joueurs et on invite à se présenter
insert into public.notifications (user_id, type, titre, corps)
select p.id, 'communaute',
       'On est presque 100 sur FootZone 🎉',
       'Merci à vous. Présente-toi dans ZoneDébat : ta ville, ton city, ton poste… et trouve des joueurs près de chez toi.'
from public.profiles p
where coalesce(p.is_bot, false) = false
  and not exists (select 1 from public.notifications x where x.user_id = p.id and x.type = 'communaute');

-- 2) Chaque vendredi 17h : « envie de jouer ce week-end ? »
create or replace function public.fz_suggestion_jouer() returns int
language plpgsql security definer set search_path = public as $$
declare n int;
begin
  insert into public.notifications (user_id, type, titre, corps)
  select p.id, 'jouer',
         'Envie de jouer ce week-end ? ⚽',
         'Crée un match sur un city près de chez toi et envoie le lien à tes potes : ils te rejoignent en 10 secondes.'
  from public.profiles p
  where coalesce(p.is_bot, false) = false
    and not exists (select 1 from public.notifications x
                    where x.user_id = p.id and x.type = 'jouer'
                      and x.created_at > now() - interval '6 days');
  get diagnostics n = row_count;
  return n;
end; $$;
revoke execute on function public.fz_suggestion_jouer() from public, anon, authenticated;

select cron.unschedule('footzone-jouer') where exists (select 1 from cron.job where jobname = 'footzone-jouer');
select cron.schedule('footzone-jouer', '0 16 * * 5', $$select public.fz_suggestion_jouer()$$);

-- Vérification : nombre de joueurs prévenus pour la fête des 100
select count(*) as joueurs_prevenus from public.notifications where type = 'communaute';
