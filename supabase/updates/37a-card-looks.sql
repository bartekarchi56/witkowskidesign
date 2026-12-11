-- Two colour versions of one card (design.alt, e.g. Roma Nuda: wine red or travertine).
-- Start: the owner picks which one the card uses (owner_choose_look). Pro: customers pick on the
-- sign-up page (join_card p_look); _look() gives them the main design again if the plan drops to Start.
-- Part a of 2: the column, the cleaner, the sign-up, the owner's switch. Then run 37b.
set search_path = timbro;

alter table customers add column if not exists look smallint not null default 0 check (look in (0, 1));

create or replace function _clean_design(d jsonb) returns jsonb
language plpgsql immutable set search_path = timbro   -- it calls itself for alt
as $$
begin
  return (select coalesce(jsonb_object_agg(key, case when key = 'alt' then _clean_design(value - 'alt') else value end), '{}'::jsonb)
  from jsonb_each(coalesce(d, '{}'::jsonb))
  where key in ('style','color','ink','stamp','shape','mark','markText','empty','font','strip','tagline','icon','logo','iconLogo','stampImage','emptyImage','stripImage','hideFields','hideCount','hideReward','alt','label')
    and octet_length(value::text) < 1200000 and (key <> 'alt' or jsonb_typeof(value) = 'object'));
end $$;

drop function if exists join_card(text, text, text, text, date, boolean, text);
create or replace function join_card(p_card_id text, p_name text, p_email text default '', p_phone text default '',
  p_birth date default null, p_marketing boolean default false, p_ref text default null, p_look int default 0) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare
  v_code text; v_secret text := _token();
  v_name text := left(regexp_replace(trim(coalesce(p_name, '')), '\s+', ' ', 'g'), 60);
  v_email text := lower(left(trim(coalesce(p_email, '')), 120));
  v_phone text := left(regexp_replace(coalesce(p_phone, ''), '[^0-9+]', '', 'g'), 20);
begin
  if not exists (select 1 from cards where id = lower(p_card_id)) then
    raise exception 'This card no longer exists.' using errcode = 'P0002';
  end if;
  if v_name !~ '\S+\s+\S+' then raise exception 'Please write your full name.' using errcode = '22023'; end if;
  if v_email !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' then raise exception 'Please check your email.' using errcode = '22023'; end if;
  if v_phone !~ '^\+?[0-9]{7,15}$' then raise exception 'Please check your mobile number.' using errcode = '22023'; end if;
  if p_birth is null or p_birth > current_date - interval '13 years' or p_birth < current_date - interval '110 years' then
    raise exception 'Please check your date of birth.' using errcode = '22023';
  end if;
  loop
    v_code := _code(6);
    exit when not exists (select 1 from customers where id = v_code);
  end loop;
  -- Offers by email or SMS need consent, and in Poland that means 16 or older.
  -- p_look: the colour version they picked (kept only where the card offers one; _look() checks the plan).
  insert into customers (id, card_id, name, secret_hash, email, phone, birth_date, marketing, referred_by, look)
  values (v_code, lower(p_card_id), v_name, _hash(v_secret), v_email, v_phone, p_birth,
    coalesce(p_marketing, false) and p_birth <= current_date - interval '16 years',
    (select id from customers where id = upper(trim(coalesce(p_ref, ''))) and card_id = lower(p_card_id)),
    case when p_look = 1 and exists (select 1 from cards where id = lower(p_card_id) and design ? 'alt') then 1 else 0 end);
  insert into events (customer_id, type) values (v_code, 'joined');
  return jsonb_build_object('id', v_code, 'secret', v_secret);
end $$;

-- The owner picks which colour version is the card's main design (Start: the one everybody gets;
-- Pro: the one picked first on the sign-up page). Both versions were approved, so this is direct.
create or replace function owner_choose_look(p_card_id text) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare c cards;
begin
  select * into c from cards where id = lower(p_card_id) and business_id = _my_business();
  if not found then raise exception 'Card not found.' using errcode = 'P0002'; end if;
  if not c.design ? 'alt' then raise exception 'This card has one colour.' using errcode = '22023'; end if;
  -- The new main design: the old one with the second version's keys on top. The new second
  -- version: the old main values of those same keys (null where the main had none).
  update cards set design = jsonb_strip_nulls((design - 'alt') || (design->'alt')) || jsonb_build_object('alt',
      (select jsonb_object_agg(key, coalesce(design->key, 'null'::jsonb)) from jsonb_object_keys(design->'alt') key)),
    updated_at = now()
  where id = c.id returning * into c;
  -- Customers' choices follow the colour, not the slot.
  update customers set look = 1 - look where card_id = c.id and c.plan <> 'start';
  return _card_json(c, true);
end $$;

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
