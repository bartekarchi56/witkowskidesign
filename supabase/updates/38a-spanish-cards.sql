-- Spanish cards, part a of 2: cards.lang can be 'es' (Roma Nuda, Tenerife), with Spanish
-- notification texts and double-stamp hours on Canary Islands time. Then run 38b.
set search_path = timbro;

alter table cards drop constraint if exists cards_lang_check;
alter table cards add constraint cards_lang_check check (lang in ('it', 'en', 'pl', 'es'));

-- Double-stamp hours (messages.double): on, the weekdays (1 = Monday) and the hours [from, to), café time.
create or replace function _double_now(c cards) returns boolean
language sql stable set search_path = timbro
as $$
  select coalesce((c.messages->'double'->>'on')::boolean, false)
    and coalesce(c.messages->'double'->'week', '[]'::jsonb) @> to_jsonb(extract(isodow from l)::int)
    and extract(hour from l) >= coalesce((c.messages->'double'->>'from')::int, 15)
    and extract(hour from l) < coalesce((c.messages->'double'->>'to')::int, 17)
  -- Spanish: the only Spanish café so far (Roma Nuda) is in Tenerife (UI.cafeZone on the website).
  from (select now() at time zone case c.lang when 'pl' then 'Europe/Warsaw' when 'es' then 'Atlantic/Canary' else 'Europe/Rome' end as l) t
$$;

-- The messages a café can set, with a Spanish text too.
create or replace function _clean_messages(m jsonb) returns jsonb
language sql immutable
as $$
  select coalesce(jsonb_object_agg(k, jsonb_strip_nulls(jsonb_build_object(
    'on', coalesce(m->k->>'on', '') = 'true',
    'it', left(m->k->>'it', 140),
    'en', left(m->k->>'en', 140),
    'pl', left(m->k->>'pl', 140),
    'es', left(m->k->>'es', 140),
    'left', case when k = 'close' then greatest(1, least(3, coalesce(nullif(regexp_replace(m->k->>'left', '[^0-9]', '', 'g'), '')::int, 1))) end,
    'days', case when k = 'remind' then greatest(7, least(90, coalesce(nullif(regexp_replace(m->k->>'days', '[^0-9]', '', 'g'), '')::int, 21))) end,
    'lat', case when k = 'near' and m->k->>'lat' ~ '^-?[0-9]{1,2}(\.[0-9]{1,7})?$' and abs((m->k->>'lat')::numeric) <= 90 then (m->k->>'lat')::numeric end,
    'lng', case when k = 'near' and m->k->>'lng' ~ '^-?[0-9]{1,3}(\.[0-9]{1,7})?$' and abs((m->k->>'lng')::numeric) <= 180 then (m->k->>'lng')::numeric end,
    'week', case when k = 'double' then (select jsonb_agg(x order by x) from (select distinct (v #>> '{}')::int x
      from jsonb_array_elements(case when jsonb_typeof(m->k->'week') = 'array' then m->k->'week' else '[]'::jsonb end) v where v #>> '{}' ~ '^[1-7]$') w) end,
    'from', case when k = 'double' then greatest(0, least(23, coalesce(nullif(regexp_replace(m->k->>'from', '[^0-9]', '', 'g'), '')::int, 15))) end,
    'to', case when k = 'double' then greatest(1, least(24, coalesce(nullif(regexp_replace(m->k->>'to', '[^0-9]', '', 'g'), '')::int, 17))) end,
    'address', case when k = 'near' then nullif(left(btrim(regexp_replace(m->k->>'address', '[[:cntrl:]<>]', '', 'g')), 120), '') end,
    'url', case when k = 'review' and m->k->>'url' ~ '^https://[^[:space:]<>"]{4,}$' and length(m->k->>'url') <= 300 then m->k->>'url' end
  ))), '{}'::jsonb)
  from unnest(array['close', 'ready', 'remind', 'near', 'friend', 'double', 'birthday', 'review']) k
  where jsonb_typeof(m->k) = 'object'
$$;

-- ----------------------------------------------------------- permissions --

-- Only inside the timbro schema: other apps in this project are not touched.
grant usage on schema timbro to anon, authenticated;
revoke all on all tables in schema timbro from anon, authenticated;
revoke execute on all functions in schema timbro from public, anon, authenticated;

grant execute on function get_card(text), join_card(text, text, text, text, date, boolean, text, int), get_my_card(text, text),
  device_link(text, text), stamper_lookup(text, text), stamper_stamp(text, text, int), stamper_redeem(text, text), stamper_gift(text, text),
  wallet_register(text, text, text, text), wallet_unregister(text, text, text), wallet_updated(text, bigint), wallet_targets(text, text), reminders_due(text)
  to anon, authenticated;

grant execute on function owner_data(), owner_save_card(jsonb), owner_choose_look(text), owner_save_messages(text, jsonb), owner_send_design(text, text, jsonb, text, jsonb, jsonb),
  owner_link_code(), owner_remove_device(uuid), owner_set_device_location(uuid, text), owner_send_news(text, text), owner_news_targets(text),
  owner_import_orders(text, jsonb), owner_online_orders(text), owner_clear_orders(text, text), owner_delete_account(),
  admin_cards(), admin_publish(text, jsonb), admin_ask_changes(text, text), admin_set_plan(text, text), admin_delete_cards(text[])
  to authenticated;

-- The Stripe functions (supabase/functions/) use the service role.
grant usage on schema timbro to service_role;
grant execute on function stripe_business(uuid), stripe_set_customer(uuid, text),
  stripe_sync(text, text, text, text, text, bigint, boolean), stripe_is_admin(uuid), alert_key_ok(text),
  leads_add(jsonb), leads_list(text), leads_get(text), leads_set(text, text), leads_update(text, text, text, text) to service_role;
