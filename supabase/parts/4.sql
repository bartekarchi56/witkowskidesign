-- Timbro database, part 4 of 14. Run the parts in order.
set search_path = timbro, extensions;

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

create or replace function get_my_card(p_code text, p_secret text) returns jsonb
language sql stable security definer set search_path = timbro
as $$
  select jsonb_build_object('customer', _customer_json(m), 'card', _card_json(c))
  from customers m join cards c on c.id = m.card_id
  where m.id = upper(p_code) and m.secret_hash = _hash(p_secret)
$$;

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

create or replace function device_unlink(p_token text) returns void
language sql security definer set search_path = timbro
as $$ delete from devices where token_hash = _hash(p_token) $$;

create or replace function stamper_lookup(p_token text, p_code text) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare d devices := _device(p_token); r jsonb;
begin
  select jsonb_build_object('customer', _customer_json(m), 'card', _card_json(c)) into r
  from customers m join cards c on c.id = m.card_id
  where m.id = upper(trim(p_code)) and c.business_id = d.business_id;
  return r;   -- null: no card with this code at this café
end $$;
