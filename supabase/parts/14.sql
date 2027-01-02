-- Timbro database, part 14 of 14. Run the parts in order.
set search_path = timbro, extensions;

create or replace function gift_create(p_session text, p_business uuid, p_amount int, p_bonus int, p_email text, p_recipient text, p_note text, p_months int) returns jsonb
language plpgsql security definer set search_path = timbro as $$
declare v vouchers;
begin
  select * into v from vouchers where session = p_session;
  if not found then
    insert into vouchers (id, business_id, amount, bonus, balance, buyer_email, recipient, note, session, expires_at)
    values ('G' || _code(9), p_business, p_amount, p_bonus, p_amount + p_bonus, left(coalesce(p_email, ''), 200), left(coalesce(p_recipient, ''), 80),
      left(coalesce(p_note, ''), 300), p_session, now() + make_interval(months => greatest(p_months, 1))) returning * into v;
  end if;
  return _voucher_json(v);
end $$;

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

grant usage on schema timbro to service_role;

grant execute on function stripe_business(uuid), stripe_set_customer(uuid, text),
  stripe_sync(text, text, text, text, text, bigint, boolean), stripe_is_admin(uuid), alert_key_ok(text),
  leads_add(jsonb), leads_list(text), leads_get(text), leads_set(text, text), leads_update(text, text, text, text),
  gift_set_account(uuid, text), gift_account(uuid), gift_seller(uuid), gift_create(text, uuid, int, int, text, text, text, int), gift_get(text) to service_role;
