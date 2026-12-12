-- FootZone : modération exigée par l'App Store (règle 1.2) et Google Play
-- À coller une seule fois dans Supabase > SQL Editor > Run. Sans danger si relancé.

-- 1) Les signalements acceptent aussi le tchat de terrain, les photos et les vidéos de terrain
do $$
declare c record;
begin
  for c in select conname from pg_constraint
           where conrelid = 'public.signalements'::regclass and contype = 'c'
             and pg_get_constraintdef(oid) ilike '%cible_type%'
  loop execute format('alter table public.signalements drop constraint %I', c.conname); end loop;
end $$;
alter table public.signalements add constraint signalements_cible_type_check
  check (cible_type in ('post','comment','story','user','message','tchat','photo','lien')) not valid;

-- 2) Filtre côté base : même liste que l'appli (injures graves, racistes, homophobes, menaces)
create or replace function public.fz_norm(t text) returns text language sql immutable as $$
  select regexp_replace(regexp_replace(regexp_replace(
           translate(lower(coalesce(t,'')),
             'àâäáãåçéèêëíìîïñóòôöõúùûüýÿ0@4135$!',
             'aaaaaaceeeeiiiinooooouuuuyyoaaiessi'),
           '[^a-z'' -]', ' ', 'g'),
         '(.)\1+', '\1', 'g'),
       '\s+', ' ', 'g');
$$;

create or replace function public.fz_contenu_interdit(t text) returns boolean language sql immutable as $$
  select (' ' || public.fz_norm(t) || ' ') ~ (
    '[^a-z](' || array_to_string(array[
      'fils de pute','fdp','f d p','ntm','n t m','nique ta mere','nique ta race','nique ta soeur','ta mere la pute',
      'salope','encule','enculer','conase','pute','putes','pd','pede','pedes','tapete','tarlouze','negre','negro',
      'bamboula','bougnoule','bicot','youpin','youtre','chintok','sale noir','sale arabe','sale juif','sale blanc','sale noire',
      'retourne dans ton pays','je vais te tuer','je vais te buter','va te pendre','suicide toi','suicide-toi','kys'
    ], '|') || ')[^a-z]');
$$;

create or replace function public.fz_bloque_interdit() returns trigger language plpgsql as $$
declare v text := ''; k text; n jsonb := to_jsonb(new); o jsonb := case when tg_op = 'UPDATE' then to_jsonb(old) else '{}'::jsonb end;
begin
  -- on ne vérifie que les champs de texte ajoutés ou modifiés
  foreach k in array array['texte','pseudo','bio','sondage','calques'] loop
    if n ? k and (n->k) is distinct from (o->k) then v := v || ' ' || coalesce(n->>k, ''); end if;
  end loop;
  if v <> '' and public.fz_contenu_interdit(v) then
    raise exception 'Contenu refusé : insultes, propos haineux ou menaces sont interdits sur FootZone.' using errcode = 'P0001';
  end if;
  return new;
end $$;

do $$
declare t text;
begin
  foreach t in array array['posts','comments','messages','terrain_messages','terrain_avis','stories','profiles'] loop
    if to_regclass('public.' || t) is not null then
      execute format('drop trigger if exists fz_filtre on public.%I', t);
      execute format('create trigger fz_filtre before insert or update on public.%I for each row execute function public.fz_bloque_interdit()', t);
    end if;
  end loop;
end $$;

-- Vérification : doit renvoyer true puis false
select public.fz_contenu_interdit('espèce de fdp') as doit_etre_true, public.fz_contenu_interdit('putain de match au city') as doit_etre_false;
