-- Timbro database, part 9 of 14. Run the parts in order.
set search_path = timbro, extensions;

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

create or replace function _need_plan() returns trigger
language plpgsql security definer set search_path = timbro
as $$
declare v_biz uuid;
begin
  if tg_table_name = 'customers' then
    select business_id into v_biz from cards where id = new.card_id;
  elsif tg_table_name = 'events' then
    if new.type not in ('stamp', 'redeem', 'gift', 'bonus', 'friend') then return new; end if;
    select c.business_id into v_biz from customers m join cards c on c.id = m.card_id where m.id = new.customer_id;
  else
    v_biz := new.business_id;
  end if;
  if v_biz is not null and not _biz_live(v_biz) then
    raise exception 'PLAN_REQUIRED: the café must choose a plan before using the card';
  end if;
  return new;
end $$;

drop trigger if exists need_plan on customers;

create trigger need_plan before insert on customers for each row execute function _need_plan();
drop trigger if exists need_plan on events;

create trigger need_plan before insert on events for each row execute function _need_plan();
drop trigger if exists need_plan on devices;

create trigger need_plan before insert on devices for each row execute function _need_plan();
drop trigger if exists need_plan on link_codes;

create trigger need_plan before insert on link_codes for each row execute function _need_plan();

create table if not exists wallet_devices (
  device_id    text not null,
  customer_id  text not null references customers(id) on delete cascade,
  push_token   text not null,
  created_at   timestamptz not null default now(),
  primary key (device_id, customer_id)
);

create or replace function _pass_updated(m customers) returns bigint
language sql stable set search_path = timbro
as $$
  select (extract(epoch from greatest(m.joined_at, c.updated_at, m.reminded_at,
    coalesce((select max(e.created_at) from events e where e.customer_id = m.id), m.joined_at))) * 1000)::bigint
  from cards c where c.id = m.card_id
$$;

create or replace function wallet_register(p_code text, p_secret text, p_device text, p_push text) returns int
language plpgsql security definer set search_path = timbro
as $$
declare v_id text;
begin
  select id into v_id from customers where id = upper(p_code) and secret_hash = _hash(p_secret);
  if not found then return 401; end if;
  if length(coalesce(p_device, '')) not between 1 and 200 or length(coalesce(p_push, '')) not between 1 and 200 then return 400; end if;
  update wallet_devices set push_token = p_push where device_id = p_device and customer_id = v_id;
  if found then return 200; end if;
  insert into wallet_devices (device_id, customer_id, push_token) values (p_device, v_id, p_push);
  return 201;
end $$;

create or replace function wallet_unregister(p_code text, p_secret text, p_device text) returns int
language plpgsql security definer set search_path = timbro
as $$
begin
  if not exists (select 1 from customers where id = upper(p_code) and secret_hash = _hash(p_secret)) then return 401; end if;
  delete from wallet_devices where device_id = p_device and customer_id = upper(p_code);
  return 200;
end $$;
