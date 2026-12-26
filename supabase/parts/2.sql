-- Timbro database, part 2 of 14. Run the parts in order.
set search_path = timbro, extensions;

alter table devices add column if not exists location text not null default '';

create table if not exists link_codes (                        -- one-time codes to link a phone
  code         text primary key,
  business_id  uuid not null references businesses(id) on delete cascade,
  expires_at   timestamptz not null
);

create table if not exists events (
  id           bigint generated always as identity primary key,
  customer_id  text not null references customers(id) on delete cascade,
  device_id    uuid references devices(id) on delete set null,
  type         text not null check (type in ('joined','stamp','unstamp','redeem')),
  n            int  not null default 1,
  created_at   timestamptz not null default now()
);

create index if not exists events_customer on events(customer_id, created_at);

alter table events drop constraint if exists events_type_check;

alter table events add constraint events_type_check check (type in ('joined','stamp','unstamp','redeem','bonus','friend','gift'));

create table if not exists admins (user_id uuid primary key);   -- Witkowski Design accounts

alter table businesses enable row level security;

alter table cards      enable row level security;

alter table customers  enable row level security;

alter table devices    enable row level security;

alter table link_codes enable row level security;

alter table events     enable row level security;

alter table admins     enable row level security;

create or replace function _hash(t text) returns text
language sql immutable set search_path = timbro, extensions
as $$ select encode(digest(t, 'sha256'), 'hex') $$;

create or replace function _code(len int) returns text
language plpgsql volatile set search_path = timbro, extensions
as $$
declare
  chars text := 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  b bytea := gen_random_bytes(len);
  out text := '';
begin
  for i in 0 .. len - 1 loop
    out := out || substr(chars, (get_byte(b, i) % 32) + 1, 1);
  end loop;
  return out;
end $$;

create or replace function _token() returns text
language sql volatile set search_path = timbro, extensions
as $$ select encode(gen_random_bytes(24), 'hex') $$;

create or replace function _is_admin() returns boolean
language sql stable security definer set search_path = timbro
as $$ select exists (select 1 from admins where user_id = auth.uid()) $$;

create or replace function _my_business() returns uuid
language sql stable security definer set search_path = timbro
as $$ select id from businesses where owner_id = auth.uid() $$;

create or replace function _profile() returns jsonb
language sql stable security definer set search_path = timbro
as $$
  select coalesce(
    (select jsonb_build_object('name', contact_name, 'business', name, 'type', kind, 'city', city,
       'address', address, 'phone', phone, 'instagram', instagram) from businesses where owner_id = auth.uid()),
    (select jsonb_build_object('name', left(m->>'name', 60), 'business', left(m->>'business', 40), 'type', left(m->>'type', 20),
       'city', left(m->>'city', 40), 'address', left(m->>'address', 100), 'phone', left(m->>'phone', 30), 'instagram', left(m->>'instagram', 40))
     from (select coalesce(raw_user_meta_data, '{}'::jsonb) m from auth.users where id = auth.uid()) u),
    '{}'::jsonb)
$$;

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
