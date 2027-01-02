-- Update 42: a till phone linked again keeps its one line in the owner's list, and "Unlink" on the phone removes it.
-- Paste it all into the SQL editor and run it once. Old versions of the app keep working.

set search_path = timbro, extensions;

-- p_old: the token this phone already had. Linked again, it keeps its one line in the owner's list (and its place).
drop function if exists device_link(text, text);
create or replace function device_link(p_code text, p_name text, p_old text default null) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare
  v_biz uuid; v_token text := _token(); v_id uuid; v_name text := coalesce(nullif(left(trim(p_name), 40), ''), 'Cassa');
begin
  delete from link_codes where expires_at < now();
  delete from link_codes where code = upper(trim(p_code)) returning business_id into v_biz;
  if v_biz is null then raise exception 'This code has expired or was already used. Ask the owner for a new one.' using errcode = '28000'; end if;
  update devices set name = v_name, token_hash = _hash(v_token) where token_hash = _hash(p_old) and business_id = v_biz returning id into v_id;
  if v_id is null then
    delete from devices where token_hash = _hash(p_old);      -- the phone moved to another café
    insert into devices (business_id, name, token_hash) values (v_biz, v_name, _hash(v_token)) returning id into v_id;
  end if;
  return jsonb_build_object('token', v_token, 'id', v_id, 'business', (select name from businesses where id = v_biz));
end $$;

-- "Unlink" pressed on the phone itself: it leaves the owner's list too. The stamps it gave stay.
create or replace function device_unlink(p_token text) returns void
language sql security definer set search_path = timbro
as $$ delete from devices where token_hash = _hash(p_token) $$;

-- ----------------------------------------------------------- permissions --

-- Only inside the timbro schema: other apps in this project are not touched.
grant usage on schema timbro to anon, authenticated;
revoke all on all tables in schema timbro from anon, authenticated;
revoke execute on all functions in schema timbro from public, anon, authenticated;

grant execute on function get_card(text), join_card(text, text, text, text, date, boolean, text, int), get_my_card(text, text),
  device_link(text, text, text), device_unlink(text), stamper_lookup(text, text), stamper_stamp(text, text, int), stamper_redeem(text, text), stamper_gift(text, text),
  gift_shop(uuid), gift_get(text), stamper_voucher(text, text), stamper_voucher_spend(text, text, int), gift_by_session(text),
  wallet_register(text, text, text, text), wallet_unregister(text, text, text), wallet_updated(text, bigint), wallet_targets(text, text), reminders_due(text)
  to anon, authenticated;

grant execute on function owner_data(), owner_save_card(jsonb), owner_choose_look(text), owner_save_messages(text, jsonb), owner_send_design(text, text, jsonb, text, jsonb, jsonb),
  owner_link_code(), owner_remove_device(uuid), owner_set_device_location(uuid, text), owner_send_news(text, text), owner_news_targets(text),
  owner_import_orders(text, jsonb), owner_online_orders(text), owner_clear_orders(text, text), owner_gift_save(jsonb), owner_gifts(), owner_delete_account(),
  admin_cards(), admin_publish(text, jsonb), admin_ask_changes(text, text), admin_set_plan(text, text), admin_delete_cards(text[])
  to authenticated;

-- The Stripe functions (supabase/functions/) use the service role.
grant usage on schema timbro to service_role;
grant execute on function stripe_business(uuid), stripe_set_customer(uuid, text),
  stripe_sync(text, text, text, text, text, bigint, boolean), stripe_is_admin(uuid), alert_key_ok(text),
  leads_add(jsonb), leads_list(text), leads_get(text), leads_set(text, text), leads_update(text, text, text, text),
  gift_set_account(uuid, text), gift_account(uuid), gift_seller(uuid), gift_create(text, uuid, int, int, text, text, text, int), gift_get(text) to service_role;
