-- Timbro database, part 13 of 14. Run the parts in order.
set search_path = timbro, extensions;

create table if not exists voucher_spends (
  id bigint generated always as identity primary key,
  voucher_id text not null references vouchers(id) on delete cascade,
  device_id uuid references devices(id) on delete set null,
  amount int not null, created_at timestamptz not null default now()
);

create or replace function _voucher_json(v vouchers) returns jsonb language sql stable set search_path = timbro as $$
  select jsonb_build_object('code', v.id, 'amount', v.amount, 'bonus', v.bonus, 'balance', v.balance, 'recipient', v.recipient,
    'note', v.note, 'expires', v.expires_at, 'expired', coalesce(v.expires_at < now(), false), 'business', b.name, 'businessId', b.id,
    'design', coalesce(b.gift->'design', '{}'),
    'card', (select _card_json(c) from cards c where c.business_id = b.id order by c.created_at limit 1))
  from businesses b where b.id = v.business_id $$;

create or replace function owner_gift_save(p_gift jsonb) returns jsonb language plpgsql security definer set search_path = timbro as $$
declare v_biz uuid := _my_business(); v_am jsonb; d jsonb := coalesce(p_gift->'design', '{}'); v_design jsonb;
begin
  if v_biz is null then raise exception 'Create your card first.' using errcode = 'P0002'; end if;
  select coalesce(jsonb_agg(jsonb_build_object('amount', least(greatest((a->>'amount')::int, 100), 100000), 'bonus', least(greatest(coalesce((a->>'bonus')::int, 0), 0), 100000))), '[]')
    into v_am from jsonb_array_elements(coalesce(p_gift->'amounts', '[]')) a where (a->>'amount') ~ '^\d+$';
  v_design := jsonb_strip_nulls(jsonb_build_object(
    'color', case when d->>'color' ~ '^#[0-9A-Fa-f]{6}$' then d->>'color' end,
    'text',  case when d->>'text'  ~ '^#[0-9A-Fa-f]{6}$' then d->>'text' end,
    'logo',  case when d->>'logo' ~ '^data:image/(png|jpeg|webp);base64,' and length(d->>'logo') < 300000 then d->>'logo' end,
    'bg',    case when d->>'bg'   ~ '^data:image/(png|jpeg|webp);base64,' and length(d->>'bg')   < 500000 then d->>'bg' end));
  update businesses set gift = jsonb_build_object('on', coalesce((p_gift->>'on')::boolean, false), 'amounts', v_am,
    'months', least(greatest(coalesce((p_gift->>'months')::int, 12), 1), 60), 'design', v_design) where id = v_biz;
  return (select jsonb_build_object('gift', gift, 'connected', stripe_account is not null) from businesses where id = v_biz);
end $$;

create or replace function owner_gifts() returns jsonb language sql stable security definer set search_path = timbro as $$
  select jsonb_build_object('gift', b.gift, 'connected', b.stripe_account is not null, 'business', b.id,
    'sold', coalesce((select jsonb_agg(jsonb_build_object('code', v.id, 'amount', v.amount, 'bonus', v.bonus, 'balance', v.balance,
      'recipient', v.recipient, 'email', v.buyer_email, 'created', v.created_at, 'expires', v.expires_at) order by v.created_at desc)
      from vouchers v where v.business_id = b.id), '[]'))
  from businesses b where b.id = _my_business() $$;

create or replace function gift_shop(p_business uuid) returns jsonb language sql stable security definer set search_path = timbro as $$
  select jsonb_build_object('name', b.name, 'gift', b.gift, 'ready', b.stripe_account is not null and coalesce((b.gift->>'on')::boolean, false),
    'card', (select _card_json(c) from cards c where c.business_id = b.id order by c.created_at limit 1))
  from businesses b where b.id = p_business $$;

create or replace function gift_get(p_code text) returns jsonb language sql stable security definer set search_path = timbro as $$
  select _voucher_json(v) from vouchers v where v.id = upper(trim(p_code)) $$;

create or replace function stamper_voucher(p_token text, p_code text) returns jsonb language plpgsql security definer set search_path = timbro as $$
declare d devices := _device(p_token); v vouchers;
begin
  select * into v from vouchers where id = upper(trim(p_code)) and business_id = d.business_id;
  return case when found then _voucher_json(v) end;
end $$;

create or replace function stamper_voucher_spend(p_token text, p_code text, p_amount int) returns jsonb language plpgsql security definer set search_path = timbro as $$
declare d devices := _device(p_token); v vouchers;
begin
  select * into v from vouchers where id = upper(trim(p_code)) and business_id = d.business_id for update;
  if not found then raise exception 'Gift card not found.' using errcode = 'P0002'; end if;
  if v.expires_at < now() then raise exception 'This gift card has expired.' using errcode = '22023'; end if;
  if p_amount is null or p_amount <= 0 or p_amount > v.balance then raise exception 'Not enough credit on the card.' using errcode = '22023'; end if;
  update vouchers set balance = balance - p_amount where id = v.id returning * into v;
  insert into voucher_spends (voucher_id, device_id, amount) values (v.id, d.id, p_amount);
  return _voucher_json(v);
end $$;

create or replace function gift_by_session(p_session text) returns jsonb language sql stable security definer set search_path = timbro as $$
  select _voucher_json(v) from vouchers v where v.session = p_session and p_session like 'cs\_%' $$;

create or replace function gift_set_account(p_business uuid, p_account text) returns void language sql security definer set search_path = timbro as $$
  update businesses set stripe_account = p_account where id = p_business $$;

create or replace function gift_account(p_user uuid) returns jsonb language sql stable security definer set search_path = timbro as $$
  select jsonb_build_object('id', b.id, 'account', b.stripe_account, 'email', (select email from auth.users where id = p_user), 'name', b.name)
  from businesses b where b.owner_id = p_user $$;

create or replace function gift_seller(p_business uuid) returns jsonb language sql stable security definer set search_path = timbro as $$
  select jsonb_build_object('name', b.name, 'account', b.stripe_account, 'gift', b.gift,
    'plan', (select c.plan from cards c where c.business_id = b.id order by c.created_at limit 1))
  from businesses b where b.id = p_business $$;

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
