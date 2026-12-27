-- Klynzo Security Hardening Migration (sharp-edges & insecure-defaults audit)
-- 1. Prevent privilege escalation on public.erp_profiles (non-admins cannot change erp_role, b2b_tier, or login counts)
-- 2. Bound public.product_reviews inserts and prevent unauthenticated spoofing of verified_purchase
-- 3. Bound public.b2b_rfqs inserts and force initial status = 'Open'

-- 1. erp_profiles RLS hardening
DROP POLICY IF EXISTS "Users upsert own profile" ON public.erp_profiles;
DROP POLICY IF EXISTS "Admins manage all erp_profiles" ON public.erp_profiles;
DROP POLICY IF EXISTS "Users update own safe erp_profile fields" ON public.erp_profiles;

CREATE POLICY "Admins manage all erp_profiles"
  ON public.erp_profiles FOR ALL TO authenticated
  USING (COALESCE(auth.jwt() -> 'app_metadata' ->> 'role', '') = 'admin')
  WITH CHECK (COALESCE(auth.jwt() -> 'app_metadata' ->> 'role', '') = 'admin');

CREATE POLICY "Users update own safe erp_profile fields"
  ON public.erp_profiles FOR UPDATE TO authenticated
  USING (auth.uid() = user_id)
  WITH CHECK (auth.uid() = user_id);

CREATE OR REPLACE FUNCTION public.guard_erp_profile_role()
RETURNS trigger
LANGUAGE plpgsql
SET search_path TO 'public'
AS $$
BEGIN
  -- Allow SECURITY DEFINER RPCs (e.g. record_portal_login), service_role, and admins
  IF current_user IN ('postgres', 'supabase_admin')
     OR COALESCE(auth.role(), 'service_role') = 'service_role'
     OR COALESCE(auth.jwt() -> 'app_metadata' ->> 'role', '') = 'admin' THEN
    RETURN NEW;
  END IF;

  IF TG_OP = 'INSERT' THEN
    IF COALESCE(NEW.erp_role, 'pending') <> 'pending'
       OR COALESCE(NEW.b2b_tier, 'Retail') <> 'Retail'
       OR COALESCE(NEW.erp_login_count, 0) <> 0
       OR COALESCE(NEW.b2b_login_count, 0) <> 0 THEN
      RAISE EXCEPTION 'Only administrators may modify ERP roles, tiers, or login counters';
    END IF;
  ELSIF TG_OP = 'UPDATE' THEN
    IF NEW.erp_role IS DISTINCT FROM OLD.erp_role
       OR NEW.b2b_tier IS DISTINCT FROM OLD.b2b_tier
       OR NEW.erp_login_count IS DISTINCT FROM OLD.erp_login_count
       OR NEW.b2b_login_count IS DISTINCT FROM OLD.b2b_login_count THEN
      RAISE EXCEPTION 'Only administrators may modify ERP roles, tiers, or login counters';
    END IF;
  END IF;

  RETURN NEW;
END;
$$;

DROP TRIGGER IF EXISTS trg_guard_erp_profile_role ON public.erp_profiles;
CREATE TRIGGER trg_guard_erp_profile_role
  BEFORE INSERT OR UPDATE ON public.erp_profiles
  FOR EACH ROW EXECUTE FUNCTION public.guard_erp_profile_role();

-- 2. product_reviews anti-spam & anti-spoof hardening
DROP POLICY IF EXISTS "product_reviews public insert" ON public.product_reviews;
CREATE POLICY "product_reviews public insert"
  ON public.product_reviews FOR INSERT TO public
  WITH CHECK (
    length(trim(reviewer_name)) BETWEEN 2 AND 80
    AND length(trim(comment)) BETWEEN 3 AND 1000
    AND COALESCE(length(company_name), 0) <= 100
    AND rating BETWEEN 1 AND 5
    AND (
      verified_purchase = false
      OR COALESCE(auth.jwt() -> 'app_metadata' ->> 'role', '') = 'admin'
    )
  );

-- 3. b2b_rfqs anti-spam & status lock hardening
DROP POLICY IF EXISTS "b2b_rfqs public insert" ON public.b2b_rfqs;
CREATE POLICY "b2b_rfqs public insert"
  ON public.b2b_rfqs FOR INSERT TO public
  WITH CHECK (
    length(trim(buyer_name)) BETWEEN 2 AND 100
    AND length(trim(phone)) BETWEEN 6 AND 32
    AND length(trim(product_name)) BETWEEN 1 AND 240
    AND COALESCE(length(note), 0) <= 1000
    AND quantity BETWEEN 1 AND 1000000
    AND status = 'Open'
  );
