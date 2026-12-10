-- Studio: delete test cards (and their customers). A café with a plan that still renews
-- keeps its cards: cancel it in Stripe first. The café's account itself stays.
-- admin_cards also sends each card's number of customers, for the confirm message.
set search_path = timbro;

create or replace function admin_delete_cards(p_ids text[]) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare v_kept text[]; v_done int;
begin
  if not _is_admin() then raise exception 'Only Witkowski Design can delete cards.' using errcode = '42501'; end if;
  select coalesce(array_agg(c.id), '{}') into v_kept from cards c join businesses b on b.id = c.business_id
    where c.id = any(p_ids) and b.stripe_subscription is not null and not b.billing_canceling
      and b.billing_status in ('trialing', 'active', 'past_due', 'unpaid');
  delete from cards where id = any(p_ids) and not (id = any(v_kept));
  get diagnostics v_done = row_count;
  return jsonb_build_object('deleted', v_done, 'kept', to_jsonb(v_kept));
end $$;

create or replace function admin_cards() returns jsonb
language plpgsql stable security definer set search_path = timbro
as $$
begin
  if not _is_admin() then raise exception 'Only Witkowski Design can open the Studio.' using errcode = '42501'; end if;
  -- Each card comes with its owner's contact details, so you can get in touch.
  return coalesce((select jsonb_agg(_card_json(c, true) || jsonb_build_object('contact', jsonb_build_object(
      'name', b.contact_name, 'email', u.email, 'phone', b.phone, 'city', b.city, 'address', b.address, 'instagram', b.instagram),
      'billing', _billing_json(b), 'customerCount', (select count(*) from customers x where x.card_id = c.id))
    order by c.created_at)
    from cards c join businesses b on b.id = c.business_id left join auth.users u on u.id = b.owner_id), '[]'::jsonb);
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
  admin_cards(), admin_publish(text, jsonb), admin_ask_changes(text, text), admin_set_plan(text, text), admin_delete_cards(text[])
  to authenticated;

-- The Stripe functions (supabase/functions/) use the service role.
grant usage on schema timbro to service_role;
grant execute on function stripe_business(uuid), stripe_set_customer(uuid, text),
  stripe_sync(text, text, text, text, text, bigint, boolean), stripe_is_admin(uuid), alert_key_ok(text),
  leads_add(jsonb), leads_list(text), leads_get(text), leads_set(text, text), leads_update(text, text, text, text),
  gift_set_account(uuid, text), gift_account(uuid), gift_seller(uuid), gift_create(text, uuid, int, int, text, text, text, int), gift_get(text) to service_role;
