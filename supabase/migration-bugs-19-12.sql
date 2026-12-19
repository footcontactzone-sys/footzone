-- FOOTZONE — corrections du 19/12 : les posts des bots disent « city » et non « five »
-- À coller dans Supabase > SQL Editor > Run. Ne touche qu'aux posts des comptes bots.
update public.posts p
set texte = regexp_replace(regexp_replace(p.texte, '#[Ff]ive\M', '#City', 'g'), '\m([Ll]e|[Uu]n|[Dd]u|[Aa]u|[Ee]n) five\M', '\1 city', 'g')
where p.texte ~* '\mfive\M'
  and exists (select 1 from public.profiles pr where pr.id = p.author_id and coalesce(pr.is_bot, false));
-- Vérification : il ne doit plus rester de « five » chez les bots
select count(*) as posts_bots_avec_five from public.posts p
where p.texte ~* '\mfive\M' and exists (select 1 from public.profiles pr where pr.id = p.author_id and coalesce(pr.is_bot, false));
