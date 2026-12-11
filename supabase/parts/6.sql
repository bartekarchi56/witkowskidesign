-- Timbro database, part 6 of 13. Run the parts in order.
set search_path = timbro, extensions;

create or replace function owner_choose_look(p_card_id text) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare c cards;
begin
  select * into c from cards where id = lower(p_card_id) and business_id = _my_business();
  if not found then raise exception 'Card not found.' using errcode = 'P0002'; end if;
  if not c.design ? 'alt' then raise exception 'This card has one colour.' using errcode = '22023'; end if;
  -- The new main design: the old one with the second version's keys on top. The new second
  -- version: the old main values of those same keys (null where the main had none).
  update cards set design = jsonb_strip_nulls((design - 'alt') || (design->'alt')) || jsonb_build_object('alt',
      (select jsonb_object_agg(key, coalesce(design->key, 'null'::jsonb)) from jsonb_object_keys(design->'alt') key)),
    updated_at = now()
  where id = c.id returning * into c;
  -- Customers' choices follow the colour, not the slot.
  update customers set look = 1 - look where card_id = c.id and c.plan <> 'start';
  return _card_json(c, true);
end $$;

create or replace function owner_send_design(p_card_id text, p_kind text, p_design jsonb, p_note text, p_images jsonb, p_links jsonb) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare c cards;
begin
  select * into c from cards where id = lower(p_card_id) and business_id = _my_business();
  if not found then raise exception 'Card not found.' using errcode = 'P0002'; end if;
  if jsonb_array_length(coalesce(p_images, '[]')) > 8 then raise exception 'Up to 8 images.'; end if;
  update cards set review = jsonb_build_object(
    'status', 'pending',
    'kind', case when p_kind = 'request' then 'request' else 'proposal' end,
    'design', case when p_kind = 'request' then '{}'::jsonb else _clean_design(p_design) end,
    'note', left(coalesce(p_note, ''), 2000),
    'images', coalesce(p_images, '[]'::jsonb),
    'links', coalesce(p_links, '[]'::jsonb),
    'sentAt', (extract(epoch from now()) * 1000)::bigint,
    'reply', '')
  where id = c.id returning * into c;
  return _card_json(c, true);
end $$;

create or replace function owner_link_code() returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare v_biz uuid := _my_business(); v_code text;
begin
  if v_biz is null then raise exception 'Create your card first.' using errcode = 'P0002'; end if;
  delete from link_codes where business_id = v_biz or expires_at < now();
  v_code := _code(8);
  insert into link_codes (code, business_id, expires_at) values (v_code, v_biz, now() + interval '15 minutes');
  return jsonb_build_object('code', v_code, 'expiresAt', (extract(epoch from now() + interval '15 minutes') * 1000)::bigint);
end $$;

create or replace function owner_remove_device(p_device_id uuid) returns void
language sql security definer set search_path = timbro
as $$ delete from devices where id = p_device_id and business_id = _my_business() $$;

create or replace function owner_set_device_location(p_device_id uuid, p_location text) returns void
language sql security definer set search_path = timbro
as $$ update devices set location = left(trim(regexp_replace(coalesce(p_location, ''), '[[:cntrl:]]', ' ', 'g')), 60)
      where id = p_device_id and business_id = _my_business() $$;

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
