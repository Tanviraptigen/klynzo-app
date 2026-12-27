-- Klynzo B2B & ERP Online Orders upgrade:
-- 1. Add tracking_note column on public.orders for courier/shipping notes from ERP
-- 2. Allow admin role to update payment_status/paid_at even on admin-placed test/own orders
-- 3. Clean up 3 junk test categories polluting B2B Market Home (#PANJABI, #headset, ff)

ALTER TABLE public.orders
  ADD COLUMN IF NOT EXISTS tracking_note text;

CREATE OR REPLACE FUNCTION public.guard_payment_status()
RETURNS trigger
LANGUAGE plpgsql
SET search_path TO 'public'
AS $$
BEGIN
  IF (NEW.payment_status IS DISTINCT FROM OLD.payment_status
      OR NEW.paid_at IS DISTINCT FROM OLD.paid_at)
     AND COALESCE(auth.role(), 'service_role') = 'authenticated'
     AND COALESCE(auth.jwt() -> 'app_metadata' ->> 'role', '') <> 'admin'
     AND NEW.customer_id = auth.uid() THEN
    RAISE EXCEPTION 'payment_status can only be changed by the payment gateway';
  END IF;
  RETURN NEW;
END;
$$;

UPDATE public.products SET category = 'Fashion' WHERE id = 7 AND category = '#PANJABI';
UPDATE public.products SET category = 'Electronics' WHERE id = 8 AND category = '#headset';
UPDATE public.products SET active = false WHERE id = 10 AND category = 'ff' AND image_url IS NULL;
