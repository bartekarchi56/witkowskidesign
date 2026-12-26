-- Timbro database, part 8 of 14. Run the parts in order.
set search_path = timbro, extensions;

create or replace function owner_news_targets(p_card_id text) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare c cards;
begin
  select * into c from cards where id = lower(p_card_id) and business_id = _my_business() and news_at > now() - interval '15 minutes';
  if not found then return null; end if;
  return jsonb_build_object('card', _card_json(c), 'customers', coalesce((select jsonb_agg(jsonb_build_object('customer', _customer_json(m, 0),
      'pushTokens', coalesce((select jsonb_agg(w.push_token) from wallet_devices w where w.customer_id = m.id), '[]'::jsonb)))
    from (select * from customers where card_id = c.id order by last_visit desc nulls last limit 5000) m), '[]'::jsonb));
end $$;

alter table businesses add column if not exists stripe_customer     text;

alter table businesses add column if not exists stripe_subscription text;

alter table businesses add column if not exists billing_status      text not null default '';  -- trialing, active, past_due, canceled...

alter table businesses add column if not exists billing_plan        text not null default '';  -- start, plus, pro

alter table businesses add column if not exists billing_interval    text not null default '';  -- month, year

alter table businesses add column if not exists billing_period_end  timestamptz;

alter table businesses add column if not exists trial_used          boolean not null default false;

alter table businesses add column if not exists trial_until         timestamptz;                      -- the free days that start by themselves (update 41)

alter table businesses add column if not exists billing_canceling   boolean not null default false;  -- cancelled, ends at billing_period_end

create unique index if not exists businesses_stripe_customer on businesses(stripe_customer);

create or replace function stripe_business(p_user uuid) returns jsonb
language sql stable security definer set search_path = timbro
as $$
  select jsonb_build_object('id', b.id, 'name', b.name, 'email', u.email, 'phone', b.phone,
    'customer', b.stripe_customer, 'subscription', b.stripe_subscription, 'status', b.billing_status, 'trialUsed', b.trial_used,
    'trialUntil', (extract(epoch from b.trial_until) * 1000)::bigint)
  from businesses b left join auth.users u on u.id = b.owner_id where b.owner_id = p_user
$$;

create or replace function stripe_is_admin(p_user uuid) returns boolean
language sql stable security definer set search_path = timbro
as $$ select exists (select 1 from admins where user_id = p_user) $$;

create or replace function stripe_set_customer(p_business uuid, p_customer text) returns void
language sql security definer set search_path = timbro
as $$ update businesses set stripe_customer = p_customer where id = p_business and stripe_customer is null $$;

drop function if exists stripe_sync(text, text, text, text, text, bigint);   -- older version without p_canceling

create or replace function stripe_sync(p_customer text, p_subscription text, p_status text, p_plan text, p_interval text, p_period_end bigint,
  p_canceling boolean default false)
returns uuid
language plpgsql security definer set search_path = timbro
as $$
declare v_biz uuid;
begin
  update businesses set stripe_subscription = p_subscription, billing_status = coalesce(p_status, ''),
    billing_plan = coalesce(p_plan, ''), billing_interval = coalesce(p_interval, ''),
    billing_period_end = case when p_period_end is null then null else to_timestamp(p_period_end) end,
    trial_used = trial_used or p_status is not null, billing_canceling = coalesce(p_canceling, false)
  where stripe_customer = p_customer returning id into v_biz;
  if v_biz is not null and p_status in ('trialing', 'active', 'past_due') and p_plan in ('start', 'plus', 'pro') then
    update cards set plan = p_plan where business_id = v_biz;
  end if;
  return v_biz;
end $$;

alter table businesses add column if not exists billing_free boolean not null default false;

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
