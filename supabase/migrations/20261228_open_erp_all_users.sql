-- Klynzo Open ERP Access Migration
-- Allows EVERY authenticated user (Email or Google/Gmail) to access the Klynzo ERP Seller Workspace
-- automatically without waiting on #pendingView, while preserving Admin-only privileges.

-- 1. Update record_portal_login() to auto-promote new/pending ERP users to 'seller'
CREATE OR REPLACE FUNCTION public.record_portal_login(
  p_portal_type text,
  p_provider text DEFAULT 'email',
  p_origin_host text DEFAULT '',
  p_user_agent text DEFAULT ''
)
RETURNS jsonb
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, auth
AS $$
DECLARE
  v_uid uuid := auth.uid();
  v_email text := COALESCE(auth.jwt() ->> 'email', '');
  v_name text := COALESCE(auth.jwt() -> 'user_metadata' ->> 'full_name', auth.jwt() -> 'user_metadata' ->> 'name', split_part(v_email, '@', 1));
  v_avatar text := COALESCE(auth.jwt() -> 'user_metadata' ->> 'avatar_url', auth.jwt() -> 'user_metadata' ->> 'picture', '');
  v_role text := COALESCE(NULLIF(auth.jwt() -> 'app_metadata' ->> 'role', ''), '');
  v_portal text := CASE WHEN lower(p_portal_type) = 'erp' THEN 'erp' ELSE 'b2b' END;
  v_promoted boolean := false;
BEGIN
  IF v_uid IS NULL THEN
    RETURN jsonb_build_object('ok', false, 'error', 'Not authenticated');
  END IF;

  -- Open ERP for everyone: auto-grant 'seller' role on ERP login if user has no role or is pending
  IF v_portal = 'erp' AND v_role NOT IN ('admin', 'seller') THEN
    UPDATE auth.users
    SET raw_app_meta_data = COALESCE(raw_app_meta_data, '{}'::jsonb) || jsonb_build_object('role', 'seller')
    WHERE id = v_uid
      AND COALESCE(raw_app_meta_data ->> 'role', '') NOT IN ('admin', 'seller');
    v_role := 'seller';
    v_promoted := true;
  ELSIF v_role = '' THEN
    v_role := 'seller';
  END IF;

  INSERT INTO public.portal_login_entries (user_id, email, full_name, avatar_url, provider, portal_type, user_role, origin_host, user_agent)
  VALUES (v_uid, v_email, v_name, v_avatar, COALESCE(NULLIF(p_provider, ''), 'email'), v_portal, v_role, p_origin_host, left(COALESCE(p_user_agent, ''), 240));

  INSERT INTO public.erp_profiles (
    user_id, email, full_name, avatar_url, provider, erp_role,
    erp_login_count, b2b_login_count, last_erp_login, last_b2b_login, updated_at
  )
  VALUES (
    v_uid, v_email, v_name, v_avatar, COALESCE(NULLIF(p_provider, ''), 'email'), v_role,
    CASE WHEN v_portal = 'erp' THEN 1 ELSE 0 END,
    CASE WHEN v_portal = 'b2b' THEN 1 ELSE 0 END,
    CASE WHEN v_portal = 'erp' THEN now() ELSE NULL END,
    CASE WHEN v_portal = 'b2b' THEN now() ELSE NULL END,
    now()
  )
  ON CONFLICT (user_id) DO UPDATE SET
    email = excluded.email,
    full_name = COALESCE(NULLIF(excluded.full_name, ''), public.erp_profiles.full_name),
    avatar_url = COALESCE(NULLIF(excluded.avatar_url, ''), public.erp_profiles.avatar_url),
    provider = excluded.provider,
    erp_role = CASE
      WHEN public.erp_profiles.erp_role = 'admin' THEN 'admin'
      WHEN excluded.erp_role IN ('admin', 'seller') THEN excluded.erp_role
      ELSE public.erp_profiles.erp_role
    END,
    erp_login_count = public.erp_profiles.erp_login_count + (CASE WHEN v_portal = 'erp' THEN 1 ELSE 0 END),
    b2b_login_count = public.erp_profiles.b2b_login_count + (CASE WHEN v_portal = 'b2b' THEN 1 ELSE 0 END),
    last_erp_login = CASE WHEN v_portal = 'erp' THEN now() ELSE public.erp_profiles.last_erp_login END,
    last_b2b_login = CASE WHEN v_portal = 'b2b' THEN now() ELSE public.erp_profiles.last_b2b_login END,
    updated_at = now();

  RETURN jsonb_build_object('ok', true, 'portal', v_portal, 'role', v_role, 'promoted', v_promoted);
END;
$$;

GRANT EXECUTE ON FUNCTION public.record_portal_login(text, text, text, text) TO authenticated;

-- 2. Backfill all existing non-admin users so they immediately have ERP seller access
UPDATE auth.users
SET raw_app_meta_data = COALESCE(raw_app_meta_data, '{}'::jsonb) || jsonb_build_object('role', 'seller')
WHERE COALESCE(raw_app_meta_data ->> 'role', '') NOT IN ('admin', 'seller');

UPDATE public.erp_profiles
SET erp_role = 'seller', updated_at = now()
WHERE COALESCE(erp_role, '') NOT IN ('admin', 'seller');
