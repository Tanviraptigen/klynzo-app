import "jsr:@supabase/functions-js/edge-runtime.d.ts";

const corsHeaders = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { ...corsHeaders, "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });

const ALLOWED_VOICES = new Set(["Aoede", "Kore", "Puck", "Charon", "Zephyr", "Leda"]);
const hits = new Map<string, { count: number; resetAt: number }>();

function rateLimited(ip: string) {
  const now = Date.now();
  const v = hits.get(ip);
  if (!v || v.resetAt <= now) {
    hits.set(ip, { count: 1, resetAt: now + 60_000 });
    return false;
  }
  v.count++;
  return v.count > 24;
}

function base64ToBytes(b64: string): Uint8Array {
  const bin = atob(b64);
  const out = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i);
  return out;
}

// Gemini TTS returns raw 24kHz 16-bit mono PCM (audio/L16).
// Wrap it in a standard 44-byte RIFF/WAV header so all browsers play it natively.
function pcmToWav(pcm: Uint8Array, sampleRate = 24000, channels = 1, bitDepth = 16): Uint8Array {
  const byteRate = (sampleRate * channels * bitDepth) / 8;
  const blockAlign = (channels * bitDepth) / 8;
  const wav = new Uint8Array(44 + pcm.byteLength);
  const view = new DataView(wav.buffer);
  const writeStr = (off: number, s: string) => {
    for (let i = 0; i < s.length; i++) view.setUint8(off + i, s.charCodeAt(i));
  };
  writeStr(0, "RIFF");
  view.setUint32(4, 36 + pcm.byteLength, true);
  writeStr(8, "WAVE");
  writeStr(12, "fmt ");
  view.setUint32(16, 16, true);
  view.setUint16(20, 1, true); // PCM
  view.setUint16(22, channels, true);
  view.setUint32(24, sampleRate, true);
  view.setUint32(28, byteRate, true);
  view.setUint16(32, blockAlign, true);
  view.setUint16(34, bitDepth, true);
  writeStr(36, "data");
  view.setUint32(40, pcm.byteLength, true);
  wav.set(pcm, 44);
  return wav;
}

Deno.serve(async (req: Request) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: corsHeaders });
  if (req.method !== "POST") return json({ error: "Method not allowed" }, 405);

  const apiKey = Deno.env.get("GEMINI_API_KEY");
  if (!apiKey) {
    return json({ error: "Gemini TTS is not configured. Set GEMINI_API_KEY in Supabase secrets." }, 503);
  }

  const ip = req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() || "unknown";
  if (rateLimited(ip)) return json({ error: "Too many voice requests. Please wait a moment." }, 429);

  try {
    const body = await req.json();
    const rawText = String(body?.text ?? "").trim();
    const text = rawText.slice(0, 650);
    if (!text) return json({ error: "Missing text." }, 400);

    const reqVoice = String(body?.voice ?? "Aoede").trim();
    const voiceName = ALLOWED_VOICES.has(reqVoice) ? reqVoice : "Aoede";
    const model = Deno.env.get("GEMINI_TTS_MODEL") || "gemini-2.5-flash-preview-tts";

    const endpoint = `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:generateContent?key=${encodeURIComponent(apiKey)}`;
    const response = await fetch(endpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        contents: [{ parts: [{ text }] }],
        generationConfig: {
          responseModalities: ["AUDIO"],
          speechConfig: {
            voiceConfig: {
              prebuiltVoiceConfig: { voiceName },
            },
          },
        },
      }),
    });

    const data = await response.json();
    if (!response.ok) {
      console.error("Gemini TTS API error", response.status, data?.error?.status ?? data?.error?.message ?? "unknown");
      return json({ error: "Cloud neural voice failed. Falling back to device voice." }, 502);
    }

    const part = data?.candidates?.[0]?.content?.parts?.[0]?.inlineData;
    const b64 = String(part?.data ?? "");
    const mime = String(part?.mimeType ?? "audio/L16;rate=24000");
    if (!b64) return json({ error: "No audio returned by Gemini TTS." }, 502);

    const bytes = base64ToBytes(b64);
    const rateMatch = mime.match(/rate=(\d+)/i);
    const sampleRate = rateMatch ? Number(rateMatch[1]) : 24000;
    const audioBytes = /wav/i.test(mime) ? bytes : pcmToWav(bytes, sampleRate, 1, 16);

    return new Response(audioBytes, {
      status: 200,
      headers: {
        ...corsHeaders,
        "Content-Type": "audio/wav",
        "Cache-Control": "no-store",
      },
    });
  } catch (err) {
    console.error("klynzo-tts error", err instanceof Error ? err.message : "unknown");
    return json({ error: "TTS connection problem." }, 500);
  }
});
