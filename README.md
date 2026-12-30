# Jyotish AI — Standalone Android APK

<p align="center">
  <img alt="Platform" src="https://img.shields.io/badge/Platform-Android%208.0%2B-3ddc84?logo=android&logoColor=white">
  <img alt="Architecture" src="https://img.shields.io/badge/Architecture-arm64--v8a-0078d4">
  <img alt="Version" src="https://img.shields.io/badge/Version-1.4.1-blue">
  <img alt="16KB Page Size" src="https://img.shields.io/badge/16KB%20Page%20Size-124%2F124%20Aligned-success">
  <img alt="Offline" src="https://img.shields.io/badge/Core%20Engine-100%25%20Offline-success">
</p>

<p align="center">
  <a href="https://github.com/nayan9572/Jyotish-AI-Release/raw/main/Jyotish-AI.apk">
    <img alt="Download APK" src="https://img.shields.io/badge/⬇%20Download-Jyotish--AI.apk-2ea44f?style=for-the-badge">
  </a>
</p>

**Jyotish AI** is a standalone Android application for Vedic astrology (Jyotish) with a fully offline calculation engine, on-device JPL DE421 ephemeris, and optional AI-powered chat analysis.

- **Package ID:** `com.jyotishai.app`
- **Version:** `1.4.1` (`versionCode` 6)
- **APK File:** [`Jyotish-AI.apk`](https://github.com/nayan9572/Jyotish-AI-Release/raw/main/Jyotish-AI.apk) (68,311,278 bytes)
- **APK SHA-256:** `8B1179DC2BFBA35741AA0CE99B898C6752E4398EBE7AD973840A86470036A909`
- **Signing:** APK Signature Scheme v2 + v3 (same release key as previous release — in-place upgrade compatible)
- **16 KB Page Size:** 124/124 ARM64 `.so` libraries aligned (`PT_LOAD p_align >= 0x4000`, Android 15/16 ready)
- **Runtime:** 33 stripped ARM64 native modules (0 exposed `.py` / `.pyc` files)
- **Vault:** Embedded AES-256-GCM Owner Source Vault (`JYVLT001`, Argon2id, locked)

---

## 🛠️ What's Fixed in v1.4.1 (Reliability Release)

1. **Startup Crash Fixed (CRITICAL):** Eliminated the `NullPointerException` in `JyotishComposerUi.emitSingleLineText` that crashed the previous `v1.4.0` build immediately on launch.
2. **16 KB Page-Size Compatibility (Android 15/16):** Recompiled the 3 Chaquopy proxy libraries (`libcrypto_chaquopy.so`, `libssl_chaquopy.so`, `libsqlite3_chaquopy.so`) with NDK r27 at 16 KB page alignment; **124/124** ARM64 `.so` files (23 top-level + 101 nested) now verify `PT_LOAD >= 0x4000`.
3. **Compose Popover Recomposition Safety:** Passed non-null scroll state and `PopupProperties` into the `+` menu popover so mid-stream/timer recompositions cannot trigger null crashes.
4. **Cold-Boot Credential Hydration Race Fixed:** Removed the dead hardcoded fallback port and moved saved-provider hydration onto a dedicated daemon thread that waits for the local engine's dynamic port, retries on resume if needed, and returns structured `BACKEND_STARTING` responses instead of silent failures.
5. **Android 11–15 Package Visibility (`<queries>`):** Declared `IMAGE_CAPTURE`, `RecognitionService`, and `RECOGNIZE_SPEECH` intents in the manifest and replaced false-negative `resolveActivity()` gating with safe `ActivityNotFoundException` and `ACTION_OPEN_DOCUMENT` fallbacks.
6. **Keystore Self-Healing & Dialog Lifecycle Guards:** Added automatic one-time Android Keystore recovery on invalidated master keys (`u1.I` + Settings dialog) and `isActivityAlive` / application-context `Toast` guards across async UI callbacks.
7. **Unified Chat Composer & Date-Change Sync:** Single-parent `ChatComposer` with integrated attachment strip, auto-grow input, live voice-to-text controls, compact `+` popover, and stale-state fixes across chart date changes.
8. **Provider-Agnostic Model Integration:** 16 provider presets (adding Cloudflare Workers AI), OpenRouter `/key` auth verification, optional Free-Only Guard, live `Clear Key` purge, and Anthropic `ValidatedJsonActionProtocol` parity.
9. **Reasoning, Tool Contract & Suggestion Reliability:** Hardened `<think>`/`<reasoning>`/`<thought>` and `reasoning_details[]` JSON extraction with truncated-JSON recovery, aligned the 18-type `AstroDataRepository` contract with legacy alias canonicalization in both planner and tool execution, suppressed redundant same-profile birth-time correction comparisons, ranked core chart datasets first in fallback suggestions, and raised adaptive structured token budgets for planning and suggestion discovery.

---

## 📥 Installation (Offline)

1. Tap the **Download APK** button above, or download `Jyotish-AI.apk` from this repository (or the [`v1.4.1` Release](https://github.com/nayan9572/Jyotish-AI-Release/releases/tag/v1.4.1)).
2. Open `Jyotish-AI.apk` on your Android device.
3. If Android asks for permission, allow **"Install unknown apps"** for your file manager or browser.
4. Tap **Install**, then open **Jyotish AI** from your app drawer.

No account, owner password, or Internet connection is required to install or use local Jyotish calculations.

### Verify the APK (optional)

```bash
sha256sum Jyotish-AI.apk
# 8B1179DC2BFBA35741AA0CE99B898C6752E4398EBE7AD973840A86470036A909 (case-insensitive)
```

---

## 📱 Device Compatibility Matrix

| Requirement | Value |
| --- | --- |
| Architecture | ARM64 (`arm64-v8a`) |
| Android Version | Android 8.0 Oreo (API 26) through Android 15 (API 35) |
| Memory Page Size | 4 KB and 16 KB kernels (124/124 native libraries aligned to `0x4000`) |
| Upgrade Path | Installs directly over `v1.4.0` preserving saved charts, chats, and Keystore API keys |
| Permissions | Camera, Microphone, and file picker access requested only when used |

---

## 🔭 What Works Fully Offline (On-Device)

| Feature | Details |
| --- | --- |
| **Kundli & Natal Calculations** | Birth chart setup, Lagna, Bhavas, planets, strengths, aspects, dignities, and strictly separated Natal vs Transit 6-component BPHS Shadbala computed locally. |
| **Astronomical Ephemeris** | Accurate planetary calculations using the bundled JPL DE421 ephemeris (`skyfield_de421`). |
| **Yogas & Dasha** | Zero-null Natal & Transit Yogas, backend-verified Mahadasha / Antardasha / Pratyantardasha timelines, and plain Hindi rule interpretations with collapsible Advanced Details. |
| **24-Hour Sky & Panchang** | Sunrise, sunset, Tithi, Nakshatra, Yoga, Karana, Brahma Muhurta, Abhijit Muhurta, Rahu Kaal, and hourly sky transitions. |
| **Local Storage** | Chat sessions, birth charts, and preferences are saved privately on your device. |
| **Report Export** | Generate and export formatted Jyotish Pothi PDF reports. |

---

## ⭐ Recommended: Google Gemini API Setup (Best First Choice)

**Google Gemini is the recommended provider for most users** because it is the easiest to set up, works well for Hindi + English Jyotish answers, and offers a generous free tier for normal personal use.

### Step-by-step procedure

1. **Get a Gemini API key**
   - Open [Google AI Studio](https://aistudio.google.com/app/apikey) in your browser.
   - Sign in with your Google account.
   - Tap **Create API key** and copy the key (it starts with `AIza...`).
   - Keep the key private — never share it or commit it to GitHub.

2. **Open the AI settings in Jyotish AI**
   - Open the app, then go to the **Setup** tab.
   - You can also tap the `+` button in the chat composer and choose **AI Provider & Model**.

3. **Select Google Gemini**
   - In the provider list, choose the **Google Gemini** preset.

4. **Paste the API key**
   - Paste the copied key into the **API Key** field.
   - The key is stored securely on your device using Android Keystore AES-256-GCM.

5. **Choose a model**
   - Tap model search / auto-discover, or enter a model ID manually (for example `gemini-2.5-flash` or `gemini-2.5-pro`).

6. **Connect & Test**
   - Tap **Connect & Test** and wait for the success message.
   - If it fails, re-check the API key, Internet connection, and Gemini API quota/billing in Google AI Studio.

7. **Tune response style (optional)**
   - **Depth Sensitivity** — how deeply the app expands astrological reasoning.
   - **Adaptation Speed** — how quickly it adapts to your preferred detail level.
   - **Response Detail Preference** — `Compact`, `Normal`, or `Deep`.

8. **Start chatting**
   - Return to the chat and ask your question. AI chat needs Internet; all core Kundli, Panchang, Dasha, and report features still work fully offline.

> **Tip:** If your key is restricted in Google AI Studio, make sure the **Generative Language API** is allowed for that key.

---

## 🤖 Other AI Providers & Adaptive Token Controls (Internet Required)

1. Open the **Setup** tab (or tap **AI Provider & Model** in the `+` menu).
2. Choose from **16 provider presets**, including Google Gemini, OpenAI, Anthropic Claude, Cloudflare Workers AI, NVIDIA NIM, OpenRouter, Groq, DeepSeek, Mistral, Together, Fireworks, xAI Grok, Perplexity, Cohere, CLoD, and **Custom** OpenAI/Anthropic/Gemini-compatible endpoints (`https://host/v1`).
3. Optionally expand **Paste Configuration / Auto Detect** to paste JSON, JS/Python SDK snippets, `.env`, or `curl` commands (parsed locally with pure regex — never executed or logged).
4. Search providers/models, auto-discover `/models` or enter a custom Model ID, paste your API key (stored in Android Keystore AES-256-GCM), and tap **Connect & Test**.
5. Tune **Adaptive Settings** (`Depth Sensitivity`, `Adaptation Speed`, `Response Detail Preference`: `Compact` / `Normal` / `Deep`) and view live diagnostics.

---

## ✨ What Makes This APK Special (Astrology Engine)

- **Strict Chart Separation** — calculates `Current Chart`, verified `Natal Chart`, and `Transit-on-Natal` separately, so the birth chart is never overwritten by live transits.
- **Classical Strength Calculations** — 6-component BPHS **Shadbala**, **Bhava Bala**, planetary dignities, Parashari aspects, planetary relationships, Neechabhanga, and classical Yogas computed on-device.
- **Dasha-Linked Property Reasoning** — Vimshottari **Mahadasha / Antardasha / Pratyantardasha** timelines connected to houses, lords, occupants, and property-level activation.
- **Accurate Sidereal Sky & Panchang** — bundled JPL DE421 ephemeris, Lagna with exact degree/nakshatra/lord, 24-hour sky transitions, Tithi, Nakshatra, Yoga, Karana, Rahu Kaal, Brahma Muhurta, and Abhijit Muhurta.
- **Hindi + English Jyotish Guidance** — bilingual property explanations, North Indian Kundli chart, and exportable Jyotish Pothi PDF reports.
- **AI Chat Grounded in Real Calculations** — optional Gemini/other AI chat works on top of the app's own verified chart data, not generic guesses.

---

## ✅ Automated Release Verification

Every push and release runs the automated **APK Reliability Gate** (`.github/workflows/apk-reliability-gate.yml` / `scripts/verify_published_apk.py`), verifying v2/v3 signatures and pinned release certificate, `zipalign`, manifest SDK/version/`<queries>` contracts, 124/124 16 KB ELF alignment, native-only `app.imy`, locked `JYVLT001` vault entropy, DEX crash-safety contracts, and README SHA-256/byte-size consistency.

---

## 🐛 Feedback & Issue Reporting

If you hit a bug on your device, open an issue at **[GitHub Issues](https://github.com/nayan9572/Jyotish-AI-Release/issues)** with:
- Device model and Android version
- Steps to reproduce
- Screenshot or crash log (if available)

## ⚠️ Notes

- Core Jyotish calculations, charts, Panchang, Dasha, and local chat storage work **without Internet**.
- AI chat features require your own provider API key and an Internet connection.
- The embedded `owner_source.vault` is a locked Argon2id + AES-256-GCM archive and is not readable without the owner password.
