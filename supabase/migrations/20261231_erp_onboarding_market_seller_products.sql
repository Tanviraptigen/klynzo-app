-- Upgrade Klynzo ERP Multi-Workspace Onboarding, Per-Workspace App Market Modules,
-- and Live Seller Product Publishing into B2B Market (public.products)

-- 1. Add installed_modules (per-workspace purchased/installed modules) to erp_workspaces
ALTER TABLE public.erp_workspaces
  ADD COLUMN IF NOT EXISTS installed_modules jsonb
  NOT NULL DEFAULT '["dashboard","market","products","profile","settings"]'::jsonb;

-- 2. Add workspace_id to public.products so seller-added products know which workspace published them
ALTER TABLE public.products
  ADD COLUMN IF NOT EXISTS workspace_id uuid REFERENCES public.erp_workspaces(id) ON DELETE SET NULL;

CREATE INDEX IF NOT EXISTS idx_products_seller_ws ON public.products(seller_id, workspace_id);

-- 3. Allow any authenticated ERP user (even before JWT refresh) to insert/update/delete ONLY their own products
-- Admin products (seller_id IS NULL or owned by admin) remain readable by all, editable ONLY by admins.
DROP POLICY IF EXISTS "sellers insert own products" ON public.products;
CREATE POLICY "sellers insert own products"
  ON public.products
  FOR INSERT
  TO authenticated
  WITH CHECK (seller_id = auth.uid());

DROP POLICY IF EXISTS "sellers update own products" ON public.products;
CREATE POLICY "sellers update own products"
  ON public.products
  FOR UPDATE
  TO authenticated
  USING (seller_id = auth.uid())
  WITH CHECK (seller_id = auth.uid());

DROP POLICY IF EXISTS "sellers delete own products" ON public.products;
CREATE POLICY "sellers delete own products"
  ON public.products
  FOR DELETE
  TO authenticated
  USING (seller_id = auth.uid());

DROP POLICY IF EXISTS "sellers read own products" ON public.products;
CREATE POLICY "sellers read own products"
  ON public.products
  FOR SELECT
  TO authenticated
  USING (seller_id = auth.uid());
