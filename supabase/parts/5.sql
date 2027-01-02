-- Timbro database, part 5 of 14. Run the parts in order.
set search_path = timbro, extensions;

create or replace function stamper_stamp(p_token text, p_code text, p_delta int) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare d devices := _device(p_token); m customers; c cards; v_next int; v_extra int := 0; v_double boolean := false; v_friend text;
begin
  select m2.* into m from customers m2 join cards c2 on c2.id = m2.card_id
  where m2.id = upper(trim(p_code)) and c2.business_id = d.business_id for update of m2;
  if not found then raise exception 'No customer with that code.' using errcode = 'P0002'; end if;
  select * into c from cards where id = m.card_id;
  if p_delta > 0 and m.stamps < c.stamps_needed then
    v_double := _double_now(c);
    if v_double then v_extra := 1; end if;
    if m.referred_by is not null and not m.ref_paid and coalesce((c.messages->'friend'->>'on')::boolean, false)
       and not exists (select 1 from events where customer_id = m.id and type = 'stamp') then   -- their very first stamp only
      v_extra := v_extra + 1;
      update customers set ref_paid = true where id = m.id;
      update customers set stamps = stamps + 1 where id = m.referred_by and card_id = m.card_id and stamps < c.stamps_needed returning id into v_friend;
      if v_friend is not null then insert into events (customer_id, device_id, type, n) values (v_friend, d.id, 'friend', 1); end if;
    end if;
  end if;
  v_next := greatest(0, least(c.stamps_needed, m.stamps + case when p_delta > 0 then 1 + v_extra else -1 end));
  if v_next <> m.stamps then
    insert into events (customer_id, device_id, type, n) values (m.id, d.id, case when p_delta > 0 then 'stamp' else 'unstamp' end, 1);
    if v_next - m.stamps > 1 then insert into events (customer_id, device_id, type, n) values (m.id, d.id, 'bonus', v_next - m.stamps - 1); end if;
    update customers set stamps = v_next, last_visit = now() where id = m.id returning * into m;
  end if;
  return jsonb_build_object('customer', _customer_json(m), 'card', _card_json(c), 'extra', jsonb_build_object('double', v_double, 'friend', v_friend));
end $$;

create or replace function stamper_gift(p_token text, p_code text) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare d devices := _device(p_token); m customers; c cards;
begin
  select m2.* into m from customers m2 join cards c2 on c2.id = m2.card_id
  where m2.id = upper(trim(p_code)) and c2.business_id = d.business_id for update of m2;
  if not found then raise exception 'No customer with that code.' using errcode = 'P0002'; end if;
  select * into c from cards where id = m.card_id;
  if not coalesce((c.messages->'birthday'->>'on')::boolean, false) or not _birthday_now(m) then
    raise exception 'No birthday gift due for this customer.' using errcode = 'P0001';
  end if;
  update customers set gift_at = now(), last_visit = now() where id = m.id returning * into m;
  insert into events (customer_id, device_id, type) values (m.id, d.id, 'gift');
  return jsonb_build_object('customer', _customer_json(m), 'card', _card_json(c));
end $$;

create or replace function stamper_redeem(p_token text, p_code text) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare d devices := _device(p_token); m customers; c cards;
begin
  select m2.* into m from customers m2 join cards c2 on c2.id = m2.card_id
  where m2.id = upper(trim(p_code)) and c2.business_id = d.business_id for update of m2;
  if not found then raise exception 'No customer with that code.' using errcode = 'P0002'; end if;
  select * into c from cards where id = m.card_id;
  if m.stamps < c.stamps_needed then raise exception 'This card is not full yet.' using errcode = 'P0001'; end if;
  update customers set stamps = 0, redeemed = redeemed + 1, last_visit = now() where id = m.id returning * into m;
  insert into events (customer_id, device_id, type) values (m.id, d.id, 'redeem');
  return jsonb_build_object('customer', _customer_json(m), 'card', _card_json(c));
end $$;

create or replace function owner_data() returns jsonb
language plpgsql stable security definer set search_path = timbro
as $$
declare v_biz uuid := _my_business();
begin
  if auth.uid() is null then raise exception 'Not logged in.' using errcode = '28000'; end if;
  return jsonb_build_object(
    'isAdmin', _is_admin(),
    'profile', _profile(),
    'billing', (select _billing_json(b) from businesses b where b.id = v_biz),
    'cards', coalesce((select jsonb_agg(_card_json(c, true) order by c.created_at) from cards c where c.business_id = v_biz), '[]'::jsonb),
    'customers', coalesce((select jsonb_agg(_customer_json(m, 200) || _customer_contact(m)) from customers m join cards c on c.id = m.card_id where c.business_id = v_biz), '[]'::jsonb),
    'devices', coalesce((select jsonb_agg(jsonb_build_object('id', d.id, 'name', d.name, 'location', d.location, 'lastUsed', (extract(epoch from d.last_used) * 1000)::bigint) order by d.created_at) from devices d where d.business_id = v_biz), '[]'::jsonb)
  );
end $$;
