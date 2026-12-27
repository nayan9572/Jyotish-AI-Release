# Jyotish AI — Standalone Android APK

<p align="center">
  <img alt="Platform" src="https://img.shields.io/badge/Platform-Android%208.0%2B-3ddc84?logo=android&logoColor=white">
  <img alt="Architecture" src="https://img.shields.io/badge/Architecture-arm64--v8a-0078d4">
  <img alt="Version" src="https://img.shields.io/badge/Version-1.4.0--reasoning--orchestration-blue">
  <img alt="Offline" src="https://img.shields.io/badge/Core%20Engine-100%25%20Offline-success">
</p>

<p align="center">
  <a href="https://github.com/nayan9572/Jyotish-AI-Release/raw/main/Jyotish-AI.apk">
    <img alt="Download APK" src="https://img.shields.io/badge/⬇%20Download-Jyotish--AI.apk-2ea44f?style=for-the-badge">
  </a>
</p>

**Jyotish AI** is a standalone Android application for Vedic astrology (Jyotish) with a fully offline calculation engine, on-device JPL DE421 ephemeris, and optional AI-powered chat analysis.

- **Package ID:** `com.jyotishai.app`
- **Version:** `1.4.0-reasoning-orchestration` (versionCode 5)
- **APK File:** [`Jyotish-AI.apk`](https://github.com/nayan9572/Jyotish-AI-Release/raw/main/Jyotish-AI.apk) (68,090,094 bytes)
- **APK SHA-256:** `E116A86C9D88955946524A88C0763649B028C5929D0440FAAF8BE3933219C766`
- **Signing:** APK Signature Scheme v2 + v3 (in-place update compatible)
- **Runtime:** 33 stripped ARM64 native modules (0 `.py` / `.pyc` files)
- **Vault:** Embedded AES-256-GCM Owner Source Vault (`JYVLT001`, locked)

---

## 📥 Installation (Offline)

1. Tap the **Download APK** button above, or download `Jyotish-AI.apk` from this repository.
2. Open `Jyotish-AI.apk` on your device.
3. If Android asks for permission, allow **"Install unknown apps"** for your file manager or browser.
4. Tap **Install**, then open **Jyotish AI** from your app drawer.

No account, owner password, or Internet connection is required to install or use local Jyotish calculations.

### Verify the APK (optional)

```bash
sha256sum Jyotish-AI.apk
# E116A86C9D88955946524A88C0763649B028C5929D0440FAAF8BE3933219C766 (case-insensitive)
```

---

## 🧪 Beta Version — Feedback Needed

This is an early **beta / trial build** and is still in active development. Some features may be unstable or incomplete, especially **AI chat planning with newer or lightweight models** (planning may not work correctly).

If you find a bug, please open an issue with:
- Device model and Android version
- Steps to reproduce the problem
- Screenshot or error message (if possible)

Report here: **[GitHub Issues](https://github.com/nayan9572/Jyotish-AI-Release/issues)** — your feedback helps improve the app.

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
   - Tap model search / auto-discover, or enter a model ID manually.
   - Recommended: a current Flash model such as `gemini-2.5-flash` for fast answers, or a Pro model such as `gemini-2.5-pro` for deeper reasoning (use the exact model IDs shown by the app's model list).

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

Conversational analysis and multi-turn Q&A require an API key and Internet connection.

1. Open the **Setup** tab (or tap **AI Provider & Model** in the `+` menu).
2. Choose from **15+ provider presets**, including Google Gemini, OpenAI, Anthropic Claude, NVIDIA NIM, OpenRouter, Groq, DeepSeek, Mistral, Together, Fireworks, xAI Grok, Perplexity, Cohere, CLoD, and **Custom** OpenAI/Anthropic/Gemini-compatible endpoints (`https://host/v1`).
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

## 📱 System Requirements

| Requirement | Value |
| --- | --- |
| Architecture | ARM64 (`arm64-v8a`) |
| Operating System | Android 8.0 Oreo (API 26) or newer (targets Android 15) |
| Updates | Install directly over the previous release to preserve saved charts, chats, and Keystore API keys |
| Permissions | Camera, Microphone, and storage access are requested only when needed for attachments, voice input, or PDF export |

---

## ⚠️ Notes

- Core Jyotish calculations, charts, Panchang, Dasha, and local chat storage work **without Internet**.
- AI chat features require your own provider API key and an Internet connection.
- The embedded `owner_source.vault` is a locked AES-256-GCM archive and is not readable without the owner key.
