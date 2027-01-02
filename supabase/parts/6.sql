-- Timbro database, part 6 of 14. Run the parts in order.
set search_path = timbro, extensions;

create or replace function owner_save_card(p_card jsonb) returns jsonb
language plpgsql security definer set search_path = timbro
as $$
declare
  v_biz uuid := _my_business(); c cards; v_id text := lower(p_card->>'id'); v_plan text;
begin
  if auth.uid() is null then raise exception 'Not logged in.' using errcode = '28000'; end if;
  if v_biz is null then
    v_biz := _new_business();
  end if;
  select * into c from cards where id = v_id;
  if found and c.business_id <> v_biz then raise exception 'This card belongs to another café.' using errcode = '42501'; end if;
  if not found then
    select plan into v_plan from cards where business_id = v_biz
      order by case plan when 'chain' then 0 when 'pro' then 1 when 'plus' then 2 else 3 end limit 1;
    if v_plan is not null and v_plan = 'start' and not _is_admin() and not exists (select 1 from businesses b where b.id = v_biz
        and (b.billing_free or (b.billing_plan in ('plus', 'pro') and b.billing_status in ('trialing', 'active', 'past_due')))) then
      raise exception 'CARD_LIMIT: the Start plan has one card design' using errcode = 'P0001';
    end if;
    insert into cards (id, business_id, design, plan) values (v_id, v_biz, _clean_design(p_card->'design'), coalesce(v_plan, 'start'));
  end if;
  update cards set
    business = left(coalesce(p_card->>'business', business), 40),
    city = left(coalesce(p_card->>'city', city), 40),
    type = left(coalesce(p_card->>'type', type), 20),
    title = left(coalesce(p_card->>'title', title), 40),
    reward = left(coalesce(p_card->>'reward', reward), 60),
    title_en = left(coalesce(p_card->>'titleEn', title_en), 40),
    reward_en = left(coalesce(p_card->>'rewardEn', reward_en), 60),
    lang = case when p_card->>'lang' in ('it', 'en', 'pl', 'es', 'ru') then p_card->>'lang' else lang end,
    stamps_needed = greatest(3, least(20, coalesce((p_card->>'stampsNeeded')::int, stamps_needed))),
    updated_at = now()
  where id = v_id returning * into c;
  update businesses set name = c.business where id = v_biz;   -- the name the till phones show
  return _card_json(c, true);
end $$;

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
