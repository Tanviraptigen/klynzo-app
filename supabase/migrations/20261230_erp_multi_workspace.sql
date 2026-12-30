-- Multi-tenant ERP Workspaces: every ERP user gets their own isolated workspace(s)
-- Anyone can create multiple workspaces; strict RLS isolates each user's workspaces & data.
-- Admins stay 'admin'; all other ERP users are strictly 'seller'.

CREATE TABLE IF NOT EXISTS public.erp_workspaces (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  owner_id uuid NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  name text NOT NULL CHECK (char_length(trim(name)) BETWEEN 1 AND 80),
  business_type text NOT NULL DEFAULT 'Retail & Wholesale',
  currency text NOT NULL DEFAULT 'BDT',
  is_default boolean NOT NULL DEFAULT false,
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_erp_workspaces_owner ON public.erp_workspaces(owner_id, created_at);

CREATE TABLE IF NOT EXISTS public.erp_workspace_data (
  workspace_id uuid NOT NULL REFERENCES public.erp_workspaces(id) ON DELETE CASCADE,
  owner_id uuid NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  data_key text NOT NULL,
  payload jsonb NOT NULL DEFAULT '{}'::jsonb,
  updated_at timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (workspace_id, data_key)
);

CREATE INDEX IF NOT EXISTS idx_erp_workspace_data_owner ON public.erp_workspace_data(owner_id, workspace_id);

ALTER TABLE public.erp_workspaces ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.erp_workspace_data ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS "erp_workspaces_owner_all" ON public.erp_workspaces;
CREATE POLICY "erp_workspaces_owner_all"
  ON public.erp_workspaces
  FOR ALL
  TO authenticated
  USING (owner_id = auth.uid())
  WITH CHECK (owner_id = auth.uid());

DROP POLICY IF EXISTS "erp_workspace_data_owner_all" ON public.erp_workspace_data;
CREATE POLICY "erp_workspace_data_owner_all"
  ON public.erp_workspace_data
  FOR ALL
  TO authenticated
  USING (
    owner_id = auth.uid()
    AND EXISTS (
      SELECT 1 FROM public.erp_workspaces w
      WHERE w.id = workspace_id AND w.owner_id = auth.uid()
    )
  )
  WITH CHECK (
    owner_id = auth.uid()
    AND EXISTS (
      SELECT 1 FROM public.erp_workspaces w
      WHERE w.id = workspace_id AND w.owner_id = auth.uid()
    )
  );

-- RPC: ensure the authenticated user has at least 1 default workspace, and return all of their workspaces
CREATE OR REPLACE FUNCTION public.ensure_default_erp_workspace()
RETURNS SETOF public.erp_workspaces
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, auth
AS $$
DECLARE
  v_uid uuid := auth.uid();
  v_email text;
  v_name text;
  v_cnt integer;
BEGIN
  IF v_uid IS NULL THEN
    RAISE EXCEPTION 'Not authenticated';
  END IF;

  SELECT count(*) INTO v_cnt FROM public.erp_workspaces WHERE owner_id = v_uid;
  IF v_cnt = 0 THEN
    SELECT
      email,
      COALESCE(
        NULLIF(trim(raw_user_meta_data->>'full_name'), ''),
        NULLIF(trim(raw_user_meta_data->>'name'), ''),
        split_part(COALESCE(email, 'My'), '@', 1)
      )
    INTO v_email, v_name
    FROM auth.users
    WHERE id = v_uid;

    INSERT INTO public.erp_workspaces (owner_id, name, business_type, currency, is_default)
    VALUES (v_uid, left(COALESCE(v_name, 'My') || '''s Workspace', 72), 'Retail & Wholesale', 'BDT', true);
  END IF;

  RETURN QUERY
    SELECT * FROM public.erp_workspaces
    WHERE owner_id = v_uid
    ORDER BY is_default DESC, created_at ASC;
END;
$$;

REVOKE ALL ON FUNCTION public.ensure_default_erp_workspace() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.ensure_default_erp_workspace() TO authenticated;

-- Backfill: give every existing auth.users account its own isolated default workspace if missing
INSERT INTO public.erp_workspaces (owner_id, name, business_type, currency, is_default)
SELECT
  u.id,
  left(
    COALESCE(
      NULLIF(trim(u.raw_user_meta_data->>'full_name'), ''),
      NULLIF(trim(u.raw_user_meta_data->>'name'), ''),
      split_part(COALESCE(u.email, 'My'), '@', 1)
    ) || '''s Workspace',
    72
  ),
  'Retail & Wholesale',
  'BDT',
  true
FROM auth.users u
WHERE NOT EXISTS (
  SELECT 1 FROM public.erp_workspaces w WHERE w.owner_id = u.id
);
