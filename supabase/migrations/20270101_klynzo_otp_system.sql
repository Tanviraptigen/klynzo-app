-- Klynzo OTP Verification, Phone SMS Challenges, Forgot Password & 18+ Age Verification Schema
-- Strictly service-role protected: clients NEVER read/write OTP hashes directly.

CREATE TABLE IF NOT EXISTS public.phone_otp_challenges (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  phone text NOT NULL,
  purpose text NOT NULL CHECK (purpose IN ('signup', 'forgot_password', 'login', 'verify_phone')),
  code_hash text NOT NULL,
  attempts integer NOT NULL DEFAULT 0,
  max_attempts integer NOT NULL DEFAULT 5,
  expires_at timestamptz NOT NULL,
  consumed_at timestamptz,
  ip_hint text,
  meta jsonb NOT NULL DEFAULT '{}'::jsonb,
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_phone_otp_lookup
  ON public.phone_otp_challenges (phone, purpose, created_at DESC);

CREATE INDEX IF NOT EXISTS idx_phone_otp_expires
  ON public.phone_otp_challenges (expires_at);

ALTER TABLE public.phone_otp_challenges ENABLE ROW LEVEL SECURITY;

-- Explicitly revoke any public/client access to OTP hashes
REVOKE ALL ON TABLE public.phone_otp_challenges FROM PUBLIC, anon, authenticated;
GRANT ALL ON TABLE public.phone_otp_challenges TO service_role;

-- Store verified phone + 18+ DOB metadata on erp_profiles when present
ALTER TABLE IF EXISTS public.erp_profiles
  ADD COLUMN IF NOT EXISTS phone text,
  ADD COLUMN IF NOT EXISTS date_of_birth date,
  ADD COLUMN IF NOT EXISTS age_verified_18_plus boolean NOT NULL DEFAULT false,
  ADD COLUMN IF NOT EXISTS phone_verified_at timestamptz;

CREATE INDEX IF NOT EXISTS idx_erp_profiles_phone
  ON public.erp_profiles (phone)
  WHERE phone IS NOT NULL;

-- Fast, service-role-only lookup of auth.users by normalized E.164 phone or metadata phone
-- Used strictly inside the klynzo-otp Edge Function for phone-based signup deduplication & password reset.
CREATE OR REPLACE FUNCTION public.find_auth_user_by_phone(p_phone text)
RETURNS TABLE (user_id uuid, user_email text, user_phone text)
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, auth
AS $$
DECLARE
  v_norm text := regexp_replace(coalesce(p_phone, ''), '[^0-9+]', '', 'g');
  v_digits text := regexp_replace(coalesce(p_phone, ''), '[^0-9]', '', 'g');
BEGIN
  IF length(v_digits) < 8 THEN
    RETURN;
  END IF;
  RETURN QUERY
  SELECT u.id, u.email::text, coalesce(u.phone, u.raw_user_meta_data->>'phone')::text
  FROM auth.users u
  WHERE
    regexp_replace(coalesce(u.phone, ''), '[^0-9]', '', 'g') = v_digits
    OR regexp_replace(coalesce(u.raw_user_meta_data->>'phone', ''), '[^0-9]', '', 'g') = v_digits
    OR u.phone = v_norm
    OR (u.raw_user_meta_data->>'phone') = v_norm
  ORDER BY u.created_at ASC
  LIMIT 1;
END;
$$;

REVOKE ALL ON FUNCTION public.find_auth_user_by_phone(text) FROM PUBLIC, anon, authenticated;
GRANT EXECUTE ON FUNCTION public.find_auth_user_by_phone(text) TO service_role;

-- Housekeeping helper to purge stale OTP rows older than 24 hours
CREATE OR REPLACE FUNCTION public.cleanup_expired_phone_otps()
RETURNS integer
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public
AS $$
DECLARE
  v_deleted integer;
BEGIN
  DELETE FROM public.phone_otp_challenges
  WHERE expires_at < now() - interval '24 hours'
     OR (consumed_at IS NOT NULL AND consumed_at < now() - interval '24 hours');
  GET DIAGNOSTICS v_deleted = ROW_COUNT;
  RETURN v_deleted;
END;
$$;

REVOKE ALL ON FUNCTION public.cleanup_expired_phone_otps() FROM PUBLIC, anon, authenticated;
GRANT EXECUTE ON FUNCTION public.cleanup_expired_phone_otps() TO service_role;
