-- Timbro database, part 9 of 13. Run the parts in order.
set search_path = timbro, extensions;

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

create or replace function wallet_updated(p_device text, p_since bigint) returns jsonb
language sql stable security definer set search_path = timbro
as $$
  select jsonb_build_object('serialNumbers', coalesce(jsonb_agg(c.id || '-' || m.id), '[]'::jsonb),
    'lastUpdated', coalesce(max(_pass_updated(m)), 0)::text)
  from wallet_devices w join customers m on m.id = w.customer_id join cards c on c.id = m.card_id
  where w.device_id = p_device and _pass_updated(m) > coalesce(p_since, 0)
$$;

create or replace function wallet_targets(p_token text, p_code text) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare d devices := _device(p_token);
begin
  return coalesce((select jsonb_agg(w.push_token) from wallet_devices w join customers m on m.id = w.customer_id
    join cards c on c.id = m.card_id where m.id = upper(trim(p_code)) and c.business_id = d.business_id), '[]'::jsonb);
end $$;

create table if not exists job_keys (
  name  text primary key,
  key   text not null default _token()
);

insert into job_keys (name) values ('reminders') on conflict (name) do nothing;
