import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "jsr:@supabase/supabase-js@2";

const corsHeaders = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, GET, OPTIONS",
};

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { ...corsHeaders, "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });

const SUPPORTED_PROVIDERS = ["bulksmsbd", "alphasms", "greenweb", "sslwireless", "twilio"] as const;

function toAsciiDigits(s: string): string {
  return String(s || "").replace(/[০-৯]/g, (d) => String("০১২৩৪৫৬৭৮৯".indexOf(d)));
}

/** Normalize Bangladesh local/international & E.164 phone numbers to +<country><digits> */
function normalizePhone(raw: unknown): string | null {
  let s = toAsciiDigits(String(raw ?? "")).trim().replace(/[\s\-()]/g, "");
  if (!s) return null;
  if (s.startsWith("00")) s = "+" + s.slice(2);
  // Bangladesh local 01[3-9]XXXXXXXX (11 digits) -> +8801XXXXXXXXX
  if (/^01[3-9]\d{8}$/.test(s)) return "+88" + s;
  // Bangladesh without plus: 8801[3-9]XXXXXXXX (13 digits)
  if (/^8801[3-9]\d{8}$/.test(s)) return "+" + s;
  // Bangladesh 10 digits without leading 0: 1[3-9]XXXXXXXX
  if (/^1[3-9]\d{8}$/.test(s)) return "+880" + s;
  // Valid international E.164 (+ followed by 8..15 digits)
  if (/^\+[1-9]\d{7,14}$/.test(s)) return s;
  return null;
}

/** Exact calendar-age 18+ verification from YYYY-MM-DD */
function validateAge18Plus(dobRaw: unknown): { ok: boolean; dob?: string; age?: number; error?: string } {
  const dob = String(dobRaw ?? "").trim();
  const m = dob.match(/^(\d{4})-(\d{2})-(\d{2})$/);
  if (!m) return { ok: false, error: "Valid date of birth (YYYY-MM-DD) is required for 18+ verification." };
  const y = Number(m[1]), mo = Number(m[2]), d = Number(m[3]);
  const dt = new Date(Date.UTC(y, mo - 1, d));
  if (dt.getUTCFullYear() !== y || dt.getUTCMonth() !== mo - 1 || dt.getUTCDate() !== d) {
    return { ok: false, error: "Invalid calendar date of birth." };
  }
  const now = new Date();
  let age = now.getUTCFullYear() - y;
  const mDiff = (now.getUTCMonth() + 1) - mo;
  if (mDiff < 0 || (mDiff === 0 && now.getUTCDate() < d)) age--;
  if (age < 18) return { ok: false, age, error: "You must be at least 18 years old (18+) to create a Klynzo account." };
  if (age > 120) return { ok: false, age, error: "Please enter a valid date of birth." };
  return { ok: true, dob, age };
}

function generateOtp6(): string {
  const buf = new Uint32Array(1);
  crypto.getRandomValues(buf);
  return String(buf[0] % 1_000_000).padStart(6, "0");
}

async function hmacHash(secret: string, data: string): Promise<string> {
  const enc = new TextEncoder();
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", key, enc.encode(data));
  return Array.from(new Uint8Array(sig)).map((b) => b.toString(16).padStart(2, "0")).join("");
}

function timingSafeEq(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

function getSmsConfig() {
  const provider = (Deno.env.get("SMS_PROVIDER") || "").trim().toLowerCase();
  const apiKey = (Deno.env.get("SMS_API_KEY") || "").trim();
  const senderId = (Deno.env.get("SMS_SENDER_ID") || "Klynzo").trim();
  const twilioSid = (Deno.env.get("TWILIO_ACCOUNT_SID") || "").trim();
  const twilioToken = (Deno.env.get("TWILIO_AUTH_TOKEN") || "").trim();
  const twilioFrom = (Deno.env.get("TWILIO_FROM_NUMBER") || senderId).trim();

  if (provider === "twilio" && twilioSid && twilioToken && twilioFrom) {
    return { configured: true, provider: "twilio", apiKey: twilioToken, senderId: twilioFrom, twilioSid };
  }
  if (provider && apiKey && (SUPPORTED_PROVIDERS as readonly string[]).includes(provider)) {
    return { configured: true, provider, apiKey, senderId, twilioSid: "" };
  }
  // Auto-detect Twilio if SID + Token are set even without SMS_PROVIDER
  if (twilioSid && twilioToken && twilioFrom) {
    return { configured: true, provider: "twilio", apiKey: twilioToken, senderId: twilioFrom, twilioSid };
  }
  return { configured: false, provider: provider || "none", apiKey: "", senderId, twilioSid: "" };
}

async function dispatchSms(phoneE164: string, message: string): Promise<{ ok: boolean; error?: string }> {
  const cfg = getSmsConfig();
  if (!cfg.configured) return { ok: false, error: "SMS_PROVIDER_NOT_CONFIGURED" };

  const digits = phoneE164.replace(/^\+/, "");
  const bdLocal = digits.startsWith("880") ? "0" + digits.slice(3) : digits;

  try {
    if (cfg.provider === "bulksmsbd") {
      const url = new URL("https://bulksmsbd.net/api/smsapi");
      url.searchParams.set("api_key", cfg.apiKey);
      url.searchParams.set("type", "text");
      url.searchParams.set("number", digits);
      url.searchParams.set("senderid", cfg.senderId);
      url.searchParams.set("message", message);
      const res = await fetch(url.toString(), { method: "GET" });
      const txt = await res.text();
      if (!res.ok) return { ok: false, error: `BulkSMSBD HTTP ${res.status}` };
      try {
        const j = JSON.parse(txt);
        if (String(j.response_code) === "202") return { ok: true };
        return { ok: false, error: j.error_message || `BulkSMSBD error ${j.response_code}` };
      } catch {
        return { ok: txt.includes("202") };
      }
    }

    if (cfg.provider === "alphasms") {
      const body = new URLSearchParams({ api_key: cfg.apiKey, msg: message, to: digits });
      if (cfg.senderId && cfg.senderId !== "Klynzo") body.set("sender_id", cfg.senderId);
      const res = await fetch("https://api.sms.net.bd/sendsms", { method: "POST", body });
      const j = await res.json().catch(() => ({}));
      if (res.ok && Number(j.error) === 0) return { ok: true };
      return { ok: false, error: j.msg || `AlphaSMS HTTP ${res.status}` };
    }

    if (cfg.provider === "greenweb") {
      const body = new URLSearchParams({ token: cfg.apiKey, to: bdLocal, message });
      const res = await fetch("https://api.bdbulksms.net/api.php?json", { method: "POST", body });
      const txt = await res.text();
      if (res.ok && /sent|ok|success/i.test(txt)) return { ok: true };
      return { ok: false, error: `GreenWeb SMS failed (${res.status})` };
    }

    if (cfg.provider === "sslwireless") {
      const res = await fetch("https://smsplus.sslwireless.com/api/v3/send-sms", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          api_token: cfg.apiKey,
          sid: cfg.senderId,
          msisdn: digits,
          sms: message,
          csms_id: "KZ" + Date.now(),
        }),
      });
      const j = await res.json().catch(() => ({}));
      if (res.ok && String(j.status).toUpperCase() === "SUCCESS") return { ok: true };
      return { ok: false, error: j.error_message || `SSL Wireless HTTP ${res.status}` };
    }

    if (cfg.provider === "twilio") {
      const auth = btoa(`${cfg.twilioSid}:${cfg.apiKey}`);
      const body = new URLSearchParams({ To: phoneE164, From: cfg.senderId, Body: message });
      const res = await fetch(`https://api.twilio.com/2010-04-01/Accounts/${cfg.twilioSid}/Messages.json`, {
        method: "POST",
        headers: { Authorization: `Basic ${auth}`, "Content-Type": "application/x-www-form-urlencoded" },
        body,
      });
      if (res.ok) return { ok: true };
      const j = await res.json().catch(() => ({}));
      return { ok: false, error: j.message || `Twilio HTTP ${res.status}` };
    }

    return { ok: false, error: "Unsupported SMS provider" };
  } catch (err) {
    return { ok: false, error: err instanceof Error ? err.message : "SMS network error" };
  }
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: corsHeaders });

  const smsCfg = getSmsConfig();
  if (req.method === "GET") {
    return json({
      ok: true,
      sms_configured: smsCfg.configured,
      provider: smsCfg.configured ? smsCfg.provider : "not_configured",
      email_otp_ready: true,
      min_age: 18,
      supported_providers: SUPPORTED_PROVIDERS,
    });
  }

  let body: Record<string, unknown> = {};
  try {
    body = await req.json();
  } catch {
    return json({ ok: false, error: "Invalid JSON payload." }, 400);
  }

  const action = String(body.action || "").trim();
  if (action === "status") {
    return json({
      ok: true,
      sms_configured: smsCfg.configured,
      provider: smsCfg.configured ? smsCfg.provider : "not_configured",
      email_otp_ready: true,
      min_age: 18,
      supported_providers: SUPPORTED_PROVIDERS,
    });
  }

  const supabaseUrl = Deno.env.get("SUPABASE_URL") || "";
  const serviceKey = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") || "";
  const anonKey = Deno.env.get("SUPABASE_ANON_KEY") || "";
  if (!supabaseUrl || !serviceKey) {
    return json({ ok: false, error: "Server auth environment not initialized." }, 500);
  }

  const admin = createClient(supabaseUrl, serviceKey, { auth: { autoRefreshToken: false, persistSession: false } });
  const ipHint = (req.headers.get("x-forwarded-for") || req.headers.get("cf-connecting-ip") || "").split(",")[0].trim().slice(0, 64);

  // ── 1. SEND PHONE OTP ──
  if (action === "send_phone_otp") {
    const phone = normalizePhone(body.phone);
    if (!phone) {
      return json({ ok: false, error: "Valid phone number required (e.g. 017XXXXXXXX or +88017XXXXXXXX)." }, 400);
    }
    const purpose = String(body.purpose || "signup");
    if (!["signup", "forgot_password", "login", "verify_phone"].includes(purpose)) {
      return json({ ok: false, error: "Invalid OTP purpose." }, 400);
    }

    if (purpose === "signup") {
      const ageRes = validateAge18Plus(body.date_of_birth);
      if (!ageRes.ok) return json({ ok: false, code: "AGE_UNDER_18", error: ageRes.error }, 400);
    }

    if (!smsCfg.configured) {
      return json(
        {
          ok: false,
          code: "SMS_PROVIDER_NOT_CONFIGURED",
          error:
            "Phone SMS gateway API key is not configured yet. Please use Email OTP right now — or add SMS_PROVIDER & SMS_API_KEY in Supabase secrets to activate instant SMS OTP.",
          supported_providers: SUPPORTED_PROVIDERS,
        },
        503,
      );
    }

    // For forgot_password, ensure an account exists for this phone before spending SMS balance
    if (purpose === "forgot_password") {
      const { data: found } = await admin.rpc("find_auth_user_by_phone", { p_phone: phone });
      if (!Array.isArray(found) || found.length === 0) {
        return json({ ok: false, code: "PHONE_NOT_FOUND", error: "No Klynzo account is linked with this phone number." }, 404);
      }
    }

    // Rate limiting: 60s cooldown & max 5 OTPs per hour per phone
    const oneHourAgo = new Date(Date.now() - 3600_000).toISOString();
    const { data: recent } = await admin
      .from("phone_otp_challenges")
      .select("created_at")
      .eq("phone", phone)
      .gte("created_at", oneHourAgo)
      .order("created_at", { ascending: false })
      .limit(6);

    if (Array.isArray(recent) && recent.length > 0) {
      const lastMs = new Date(recent[0].created_at).getTime();
      const waitSec = Math.ceil((60_000 - (Date.now() - lastMs)) / 1000);
      if (waitSec > 0) {
        return json({ ok: false, code: "RATE_LIMITED", retry_after: waitSec, error: `Please wait ${waitSec}s before requesting another OTP.` }, 429);
      }
      if (recent.length >= 5) {
        return json({ ok: false, code: "HOURLY_LIMIT", error: "Too many OTP requests for this phone. Please try again in an hour." }, 429);
      }
    }

    const otp = generateOtp6();
    const codeHash = await hmacHash(serviceKey, `${phone}:${purpose}:${otp}`);
    const expiresAt = new Date(Date.now() + 5 * 60_000).toISOString();

    const { data: inserted, error: insErr } = await admin
      .from("phone_otp_challenges")
      .insert({
        phone,
        purpose,
        code_hash: codeHash,
        expires_at: expiresAt,
        ip_hint: ipHint,
        meta: { portal: String(body.portal || "klynzo").slice(0, 24) },
      })
      .select("id")
      .single();

    if (insErr || !inserted) {
      return json({ ok: false, error: "Could not create OTP challenge." }, 500);
    }

    const smsText =
      purpose === "forgot_password"
        ? `Klynzo Password Reset OTP: ${otp}. Valid for 5 minutes. Never share this code.`
        : `Klynzo Verification OTP: ${otp}. Valid for 5 minutes. Never share this code.`;

    const sent = await dispatchSms(phone, smsText);
    if (!sent.ok) {
      await admin.from("phone_otp_challenges").delete().eq("id", inserted.id);
      return json({ ok: false, code: "SMS_SEND_FAILED", error: sent.error || "Failed to deliver SMS OTP." }, 502);
    }

    return json({
      ok: true,
      challenge_id: inserted.id,
      phone,
      expires_in: 300,
      message: `6-digit OTP sent to ${phone}`,
    });
  }

  // ── HELPER: VERIFY ACTIVE OTP CHALLENGE ──
  async function verifyChallenge(phone: string, purpose: string, rawCode: unknown) {
    const code = toAsciiDigits(String(rawCode ?? "")).replace(/\D/g, "");
    if (code.length !== 6) return { ok: false, status: 400, error: "Please enter the 6-digit OTP code." };

    const { data: rows } = await admin
      .from("phone_otp_challenges")
      .select("*")
      .eq("phone", phone)
      .eq("purpose", purpose)
      .is("consumed_at", null)
      .order("created_at", { ascending: false })
      .limit(1);

    const ch = Array.isArray(rows) ? rows[0] : null;
    if (!ch) return { ok: false, status: 400, error: "No active OTP found. Please request a new code." };
    if (new Date(ch.expires_at).getTime() < Date.now()) {
      return { ok: false, status: 400, error: "OTP has expired. Please request a new code." };
    }
    if (ch.attempts >= ch.max_attempts) {
      return { ok: false, status: 429, error: "Too many wrong OTP attempts. Please request a new code." };
    }

    const expected = await hmacHash(serviceKey, `${phone}:${purpose}:${code}`);
    if (!timingSafeEq(expected, String(ch.code_hash || ""))) {
      await admin.from("phone_otp_challenges").update({ attempts: ch.attempts + 1 }).eq("id", ch.id);
      const left = Math.max(0, ch.max_attempts - (ch.attempts + 1));
      return { ok: false, status: 400, error: `Invalid OTP code. ${left} attempt(s) remaining.` };
    }

    await admin.from("phone_otp_challenges").update({ consumed_at: new Date().toISOString() }).eq("id", ch.id);
    return { ok: true, challengeId: ch.id };
  }

  // ── 2. VERIFY PHONE OTP & CREATE 18+ ACCOUNT ──
  if (action === "verify_phone_signup") {
    const phone = normalizePhone(body.phone);
    if (!phone) return json({ ok: false, error: "Valid phone number required." }, 400);

    const password = String(body.password || "");
    if (password.length < 6) return json({ ok: false, error: "Password must be at least 6 characters." }, 400);

    const fullName = String(body.full_name || "").trim();
    if (!fullName) return json({ ok: false, error: "Full name is required." }, 400);

    const ageRes = validateAge18Plus(body.date_of_birth);
    if (!ageRes.ok) return json({ ok: false, code: "AGE_UNDER_18", error: ageRes.error }, 400);

    const ver = await verifyChallenge(phone, "signup", body.otp);
    if (!ver.ok) return json({ ok: false, error: ver.error }, ver.status);

    // Prevent duplicate phone signup
    const { data: existing } = await admin.rpc("find_auth_user_by_phone", { p_phone: phone });
    if (Array.isArray(existing) && existing.length > 0) {
      return json({ ok: false, error: "An account already exists with this phone number. Use Sign in or Forgot Password." }, 409);
    }

    const emailIn = String(body.email || "").trim().toLowerCase();
    const cleanDigits = phone.replace(/\D/g, "");
    const accountEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailIn) ? emailIn : `phone.${cleanDigits}@phone.klynzo.app`;

    const { data: created, error: createErr } = await admin.auth.admin.createUser({
      email: accountEmail,
      email_confirm: true,
      phone,
      phone_confirm: true,
      password,
      user_metadata: {
        full_name: fullName,
        phone,
        date_of_birth: ageRes.dob,
        age_verified_18_plus: true,
        phone_verified: true,
      },
      app_metadata: { role: "seller" },
    });

    if (createErr || !created?.user) {
      return json({ ok: false, error: createErr?.message || "Could not create user account." }, 400);
    }

    // Exchange credentials for a real user session so client signs in immediately
    let session: Record<string, unknown> | null = null;
    if (anonKey) {
      const tokRes = await fetch(`${supabaseUrl}/auth/v1/token?grant_type=password`, {
        method: "POST",
        headers: { apikey: anonKey, "Content-Type": "application/json" },
        body: JSON.stringify({ email: accountEmail, password }),
      });
      if (tokRes.ok) {
        const s = await tokRes.json().catch(() => null);
        if (s?.access_token && s?.refresh_token) {
          session = { access_token: s.access_token, refresh_token: s.refresh_token };
        }
      }
    }

    return json({ ok: true, user_id: created.user.id, email: accountEmail, phone, session });
  }

  // ── 3. VERIFY PHONE OTP & RESET PASSWORD ──
  if (action === "verify_phone_reset_password") {
    const phone = normalizePhone(body.phone);
    if (!phone) return json({ ok: false, error: "Valid phone number required." }, 400);

    const newPassword = String(body.new_password || "");
    if (newPassword.length < 6) return json({ ok: false, error: "New password must be at least 6 characters." }, 400);

    const ver = await verifyChallenge(phone, "forgot_password", body.otp);
    if (!ver.ok) return json({ ok: false, error: ver.error }, ver.status);

    const { data: found } = await admin.rpc("find_auth_user_by_phone", { p_phone: phone });
    const row = Array.isArray(found) ? found[0] : null;
    if (!row?.user_id) {
      return json({ ok: false, error: "Account not found for this phone number." }, 404);
    }

    const { error: updErr } = await admin.auth.admin.updateUserById(row.user_id, { password: newPassword });
    if (updErr) {
      return json({ ok: false, error: updErr.message || "Could not update password." }, 400);
    }

    return json({ ok: true, email: row.user_email || "", phone, message: "Password updated successfully. You can now sign in." });
  }

  return json({ ok: false, error: "Unknown action." }, 400);
});
