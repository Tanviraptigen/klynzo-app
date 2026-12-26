-- Admin write policy for public.products_1688 so Klynzo ERP admins can
-- add, sync, update, and delete 1688 China Sourcing products cleanly.
ALTER TABLE public.products_1688 ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS "products_1688 public read" ON public.products_1688;
CREATE POLICY "products_1688 public read"
  ON public.products_1688
  FOR SELECT
  TO public
  USING (true);

DROP POLICY IF EXISTS "products_1688 admin write" ON public.products_1688;
CREATE POLICY "products_1688 admin write"
  ON public.products_1688
  FOR ALL
  TO authenticated
  USING ((auth.jwt() -> 'app_metadata' ->> 'role') = 'admin')
  WITH CHECK ((auth.jwt() -> 'app_metadata' ->> 'role') = 'admin');
