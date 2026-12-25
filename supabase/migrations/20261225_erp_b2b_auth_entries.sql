-- Klynzo Separate B2B & ERP Login Entries + Live Cross-Subdomain Config Sync
-- Applied to Supabase project: qratwfobqkbdwkyvbxol

create table if not exists public.portal_login_entries (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null,
  email text not null,
  full_name text,
  avatar_url text,
  provider text not null default 'email',
  portal_type text not null check (portal_type in ('erp', 'b2b')),
  user_role text default 'user',
  origin_host text,
  user_agent text,
  created_at timestamptz not null default now()
);

create index if not exists idx_portal_login_entries_created on public.portal_login_entries (created_at desc);
create index if not exists idx_portal_login_entries_portal on public.portal_login_entries (portal_type, created_at desc);

create table if not exists public.erp_profiles (
  user_id uuid primary key,
  email text not null,
  full_name text,
  avatar_url text,
  provider text default 'email',
  erp_role text default 'pending',
  b2b_tier text default 'Retail',
  erp_login_count int not null default 0,
  b2b_login_count int not null default 0,
  last_erp_login timestamptz,
  last_b2b_login timestamptz,
  updated_at timestamptz not null default now()
);

create table if not exists public.klynzo_erp_config (
  key text primary key,
  value jsonb not null default '{}'::jsonb,
  updated_by uuid,
  updated_at timestamptz not null default now()
);

alter table public.portal_login_entries enable row level security;
alter table public.erp_profiles enable row level security;
alter table public.klynzo_erp_config enable row level security;

-- RLS policies for portal_login_entries
drop policy if exists "Users insert own login entries" on public.portal_login_entries;
create policy "Users insert own login entries"
  on public.portal_login_entries for insert to authenticated
  with check (auth.uid() = user_id);

drop policy if exists "Users read own or admin reads all login entries" on public.portal_login_entries;
create policy "Users read own or admin reads all login entries"
  on public.portal_login_entries for select to authenticated
  using (auth.uid() = user_id or coalesce(auth.jwt() -> 'app_metadata' ->> 'role', '') in ('admin', 'seller'));

-- RLS policies for erp_profiles
drop policy if exists "Users read own or admin reads all profiles" on public.erp_profiles;
create policy "Users read own or admin reads all profiles"
  on public.erp_profiles for select to authenticated
  using (auth.uid() = user_id or coalesce(auth.jwt() -> 'app_metadata' ->> 'role', '') in ('admin', 'seller'));

drop policy if exists "Users upsert own profile" on public.erp_profiles;
create policy "Users upsert own profile"
  on public.erp_profiles for all to authenticated
  using (auth.uid() = user_id or coalesce(auth.jwt() -> 'app_metadata' ->> 'role', '') = 'admin')
  with check (auth.uid() = user_id or coalesce(auth.jwt() -> 'app_metadata' ->> 'role', '') = 'admin');

-- RLS policies for klynzo_erp_config (public read for storefront B2B config, seller/admin write)
drop policy if exists "Anyone reads b2b_market_cfg" on public.klynzo_erp_config;
create policy "Anyone reads b2b_market_cfg"
  on public.klynzo_erp_config for select to anon, authenticated
  using (key = 'b2b_market_cfg' or coalesce(auth.jwt() -> 'app_metadata' ->> 'role', '') in ('admin', 'seller'));

drop policy if exists "ERP admin/seller writes config" on public.klynzo_erp_config;
create policy "ERP admin/seller writes config"
  on public.klynzo_erp_config for all to authenticated
  using (coalesce(auth.jwt() -> 'app_metadata' ->> 'role', '') in ('admin', 'seller'))
  with check (coalesce(auth.jwt() -> 'app_metadata' ->> 'role', '') in ('admin', 'seller'));

-- RPC: Record every ERP or B2B login entry cleanly in Supabase
create or replace function public.record_portal_login(
  p_portal_type text,
  p_provider text default 'email',
  p_origin_host text default '',
  p_user_agent text default ''
)
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare
  v_uid uuid := auth.uid();
  v_email text := coalesce(auth.jwt() ->> 'email', '');
  v_name text := coalesce(auth.jwt() -> 'user_metadata' ->> 'full_name', auth.jwt() -> 'user_metadata' ->> 'name', split_part(v_email, '@', 1));
  v_avatar text := coalesce(auth.jwt() -> 'user_metadata' ->> 'avatar_url', auth.jwt() -> 'user_metadata' ->> 'picture', '');
  v_role text := coalesce(auth.jwt() -> 'app_metadata' ->> 'role', 'pending');
  v_portal text := case when lower(p_portal_type) = 'erp' then 'erp' else 'b2b' end;
begin
  if v_uid is null then
    return jsonb_build_object('ok', false, 'error', 'Not authenticated');
  end if;

  insert into public.portal_login_entries (user_id, email, full_name, avatar_url, provider, portal_type, user_role, origin_host, user_agent)
  values (v_uid, v_email, v_name, v_avatar, coalesce(nullif(p_provider, ''), 'email'), v_portal, v_role, p_origin_host, left(coalesce(p_user_agent, ''), 240));

  insert into public.erp_profiles (
    user_id, email, full_name, avatar_url, provider, erp_role,
    erp_login_count, b2b_login_count, last_erp_login, last_b2b_login, updated_at
  )
  values (
    v_uid, v_email, v_name, v_avatar, coalesce(nullif(p_provider, ''), 'email'), v_role,
    case when v_portal = 'erp' then 1 else 0 end,
    case when v_portal = 'b2b' then 1 else 0 end,
    case when v_portal = 'erp' then now() else null end,
    case when v_portal = 'b2b' then now() else null end,
    now()
  )
  on conflict (user_id) do update set
    email = excluded.email,
    full_name = coalesce(nullif(excluded.full_name, ''), public.erp_profiles.full_name),
    avatar_url = coalesce(nullif(excluded.avatar_url, ''), public.erp_profiles.avatar_url),
    provider = excluded.provider,
    erp_role = case when excluded.erp_role in ('admin', 'seller') then excluded.erp_role else public.erp_profiles.erp_role end,
    erp_login_count = public.erp_profiles.erp_login_count + (case when v_portal = 'erp' then 1 else 0 end),
    b2b_login_count = public.erp_profiles.b2b_login_count + (case when v_portal = 'b2b' then 1 else 0 end),
    last_erp_login = case when v_portal = 'erp' then now() else public.erp_profiles.last_erp_login end,
    last_b2b_login = case when v_portal = 'b2b' then now() else public.erp_profiles.last_b2b_login end,
    updated_at = now();

  return jsonb_build_object('ok', true, 'portal', v_portal, 'role', v_role);
end;
$$;

grant execute on function public.record_portal_login(text, text, text, text) to authenticated;

-- RPC: Super Admin 1-click ERP role approval (seller / admin / pending) directly from ERP Admin Control
create or replace function public.approve_erp_user(
  p_user_id uuid,
  p_role text
)
returns jsonb
language plpgsql
security definer
set search_path = public, auth
as $$
declare
  v_caller_role text := coalesce(auth.jwt() -> 'app_metadata' ->> 'role', '');
begin
  if v_caller_role <> 'admin' then
    return jsonb_build_object('ok', false, 'error', 'Admin role required');
  end if;
  if p_role not in ('admin', 'seller', 'pending') then
    return jsonb_build_object('ok', false, 'error', 'Invalid role');
  end if;

  update auth.users
  set raw_app_meta_data = coalesce(raw_app_meta_data, '{}'::jsonb) || jsonb_build_object('role', p_role)
  where id = p_user_id;

  update public.erp_profiles
  set erp_role = p_role, updated_at = now()
  where user_id = p_user_id;

  return jsonb_build_object('ok', true, 'user_id', p_user_id, 'role', p_role);
end;
$$;

grant execute on function public.approve_erp_user(uuid, text) to authenticated;
