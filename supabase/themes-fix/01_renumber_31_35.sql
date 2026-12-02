-- 01_renumber_31_35.sql
-- The shared theme list had themes 31–35 in a different order from the Vocab topics (the themes table):
--   old 31 Sport → 32, old 32 Cooking → 35, old 33 Environment → 31, old 34 Education → 33, old 35 Relationships → 34
-- This moves the theme numbers saved with speaking and writing questions and attempts to the Vocab numbers.
-- Safe to run again: it only runs once (it notes itself in "French-schema".fixes_done).
create table if not exists "French-schema".fixes_done (name text primary key, done_at timestamptz not null default now());
alter table "French-schema".fixes_done enable row level security;

do $$
declare t text;
begin
    if exists (select 1 from "French-schema".fixes_done where name = 'renumber_31_35') then
        raise notice 'Already done.';
        return;
    end if;
    foreach t in array array['speaking_questions', 'speaking_attempts', 'writing_questions', 'writing_attempts'] loop
        if to_regclass(format('"French-schema".%I', t)) is not null then
            execute format('update "French-schema".%I set theme = case theme when 31 then 32 when 32 then 35 when 33 then 31 when 34 then 33 when 35 then 34 end where theme between 31 and 35', t);
        end if;
    end loop;
    insert into "French-schema".fixes_done (name) values ('renumber_31_35');
end $$;

select theme, count(*) from "French-schema".speaking_questions where theme between 31 and 35 group by theme order by theme;
