-- Owners can delete their own account (needed by the App Store: an app that creates
-- accounts must let people delete them in the app). Removes the business, its cards,
-- customers, phones and gift cards (all cascade), then the login itself.
-- A plan that still renews must be cancelled first, so Stripe stops charging.
set search_path = timbro;

create or replace function owner_delete_account() returns jsonb
language plpgsql security definer set search_path = timbro, public
as $$
declare
  v_user uuid := auth.uid();
  b businesses;
begin
  if v_user is null then raise exception 'Log in first.'; end if;
  select * into b from businesses where owner_id = v_user;
  if found and b.stripe_subscription is not null and b.billing_status in ('trialing', 'active', 'past_due', 'unpaid') and not b.billing_canceling then
    return jsonb_build_object('error', 'subscription');
  end if;
  delete from businesses where owner_id = v_user;
  delete from admins where user_id = v_user;
  delete from auth.users where id = v_user;
  return jsonb_build_object('ok', true);
end $$;

-- ----------------------------------------------------------- permissions --

-- Only inside the timbro schema: other apps in this project are not touched.
grant usage on schema timbro to anon, authenticated;
revoke all on all tables in schema timbro from anon, authenticated;
revoke execute on all functions in schema timbro from public, anon, authenticated;

grant execute on function get_card(text), join_card(text, text, text, text, date, boolean, text), get_my_card(text, text),
  device_link(text, text), stamper_lookup(text, text), stamper_stamp(text, text, int), stamper_redeem(text, text), stamper_gift(text, text),
  gift_shop(uuid), gift_get(text), stamper_voucher(text, text), stamper_voucher_spend(text, text, int), gift_by_session(text),
  wallet_register(text, text, text, text), wallet_unregister(text, text, text), wallet_updated(text, bigint), wallet_targets(text, text), reminders_due(text)
  to anon, authenticated;

grant execute on function owner_data(), owner_save_card(jsonb), owner_save_messages(text, jsonb), owner_send_design(text, text, jsonb, text, jsonb, jsonb),
  owner_link_code(), owner_remove_device(uuid), owner_set_device_location(uuid, text), owner_send_news(text, text), owner_news_targets(text),
  owner_import_orders(text, jsonb), owner_online_orders(text), owner_clear_orders(text, text), owner_gift_save(jsonb), owner_gifts(), owner_delete_account(),
  admin_cards(), admin_publish(text, jsonb), admin_ask_changes(text, text), admin_set_plan(text, text)
  to authenticated;

-- The Stripe functions (supabase/functions/) use the service role.
grant usage on schema timbro to service_role;
grant execute on function stripe_business(uuid), stripe_set_customer(uuid, text),
  stripe_sync(text, text, text, text, text, bigint, boolean), stripe_is_admin(uuid), alert_key_ok(text),
  leads_add(jsonb), leads_list(text), leads_get(text), leads_set(text, text), leads_update(text, text, text, text),
  gift_set_account(uuid, text), gift_account(uuid), gift_seller(uuid), gift_create(text, uuid, int, int, text, text, text, int), gift_get(text) to service_role;
