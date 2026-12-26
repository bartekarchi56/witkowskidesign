-- The 30 free days start by themselves with a café's first card: no plan, no payment details.
-- After them the café chooses a plan, as before. Accounts that never could use theirs get them now.
set search_path = timbro, extensions;
alter table businesses add column if not exists trial_until timestamptz;

create or replace function _new_business() returns uuid
language plpgsql security definer set search_path = timbro
as $$
declare p jsonb := _profile(); v uuid;
begin
  -- the 30 free days start here, with the first card: no payment details (update 41)
  insert into businesses (owner_id, name, contact_name, phone, city, address, instagram, kind, trial_until)
  values (auth.uid(), coalesce(p->>'business', ''), coalesce(p->>'name', ''), coalesce(p->>'phone', ''), coalesce(p->>'city', ''),
          coalesce(p->>'address', ''), coalesce(p->>'instagram', ''), coalesce(p->>'type', ''), now() + interval '30 days')
  on conflict (owner_id) do update set owner_id = excluded.owner_id
  returning id into v;
  return v;
end $$;

create or replace function _biz_live(p_biz uuid) returns boolean
language sql stable security definer set search_path = timbro
as $$
  select exists (select 1 from businesses b where b.id = p_biz and (
    b.billing_free
    or b.trial_until > now()
    or b.billing_status in ('trialing', 'active', 'past_due', 'unpaid', 'paused')
    or not exists (select 1 from auth.users u where u.id = b.owner_id)
    or exists (select 1 from admins a where a.user_id = b.owner_id)
    or exists (select 1 from cards c where c.business_id = b.id and c.plan = 'chain')))
$$;

create or replace function _billing_json(b businesses) returns jsonb
language sql stable
as $$
  select jsonb_build_object('status', case when f.trial then 'trialing' else b.billing_status end, 'plan', case when f.trial then 'start' else b.billing_plan end,
    'interval', b.billing_interval, 'periodEnd', (extract(epoch from case when f.trial then b.trial_until else b.billing_period_end end) * 1000)::bigint,
    'trial', f.trial, 'trialUsed', b.trial_used or b.trial_until is not null,
    'customer', b.stripe_customer is not null, 'canceling', b.billing_canceling, 'live', _biz_live(b.id),
    'free', b.billing_free)
  from (select b.billing_status = '' and coalesce(b.trial_until > now(), false) as trial) f
$$;

create or replace function stripe_business(p_user uuid) returns jsonb
language sql stable security definer set search_path = timbro
as $$
  select jsonb_build_object('id', b.id, 'name', b.name, 'email', u.email, 'phone', b.phone,
    'customer', b.stripe_customer, 'subscription', b.stripe_subscription, 'status', b.billing_status, 'trialUsed', b.trial_used,
    'trialUntil', (extract(epoch from b.trial_until) * 1000)::bigint)
  from businesses b left join auth.users u on u.id = b.owner_id where b.owner_id = p_user
$$;

update businesses b set trial_until = now() + interval '30 days'
where b.trial_until is null and not b.trial_used and b.billing_status = '' and not _biz_live(b.id);

-- ----------------------------------------------------------- permissions --

-- Only inside the timbro schema: other apps in this project are not touched.
grant usage on schema timbro to anon, authenticated;
revoke all on all tables in schema timbro from anon, authenticated;
revoke execute on all functions in schema timbro from public, anon, authenticated;

grant execute on function get_card(text), join_card(text, text, text, text, date, boolean, text, int), get_my_card(text, text),
  device_link(text, text), stamper_lookup(text, text), stamper_stamp(text, text, int), stamper_redeem(text, text), stamper_gift(text, text),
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
