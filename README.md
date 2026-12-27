================================================================================
                          JYOTISH AI -- STANDALONE APK
================================================================================

Thank you for choosing Jyotish AI. This standalone Android package installs
directly on 64-bit ARM (arm64-v8a) Android devices (Android 8.0 / API 26 or
newer) without requiring an Internet connection or external server setup.

Package ID  : com.jyotishai.app
Version     : 1.4.0-reasoning-orchestration (versionCode 5)
APK File    : Jyotish-AI.apk (68,090,094 bytes)
APK SHA-256 : E116A86C9D88955946524A88C0763649B028C5929D0440FAAF8BE3933219C766
Signing     : APK Signature Scheme v2 + v3 (in-place update compatible)
Runtime     : 33 stripped ARM64 native modules (0 .py / .pyc files)
Vault       : Embedded AES-256-GCM Owner Source Vault (JYVLT001, locked)


1. INSTALLATION (OFFLINE)
-------------------------
1. Extract this ZIP archive (`Standalone.zip`). You will find exactly two files:
   - `Jyotish-AI.apk`
   - `README.txt`
2. Copy `Jyotish-AI.apk` to your Android device (via USB, file manager, or
   local transfer).
3. Tap `Jyotish-AI.apk` on the device to install or update in place.
   - If Android prompts for permission, allow "Install unknown apps" for your
     file manager or browser.
4. Once installed, open **Jyotish AI** from your app drawer.
   - No account, Owner Password, or Internet connection is required to install
     or use local Jyotish calculations.


2. WHAT WORKS COMPLETELY OFFLINE (ON-DEVICE)
--------------------------------------------
- **Kundli & Natal Calculations:** Birth chart setup, Lagna, Bhavas, planets,
  strengths, aspects, dignities, and strictly separated Natal vs Transit
  6-component BPHS Shadbala computed locally.
- **Built-in Astronomical Ephemeris:** Accurate planetary calculations using
  the bundled JPL DE421 ephemeris (`skyfield_de421`).
- **Yogas, Vimshottari Dasha & Rules:** Zero-null Natal & Transit Yogas,
  backend-verified Mahadasha / Antardasha / Pratyantardasha timelines, and
  plain Hindi rule interpretations with collapsible Advanced Details.
- **24-Hour Sky & Panchang:** Sunrise, sunset, Tithi, Nakshatra, Yoga, Karana,
  Brahma Muhurta, Abhijit Muhurta, Rahu Kaal, and hourly sky transitions.
- **Local Storage:** Chat sessions, birth charts, and preferences are saved
  privately on your device.
- **Report Export:** Generate and export formatted Jyotish Pothi PDF reports.


3. AI PROVIDERS & ADAPTIVE TOKEN CONTROLS (INTERNET REQUIRED)
-------------------------------------------------------------
To enable AI-powered conversational analysis and multi-turn Q&A:

1. Open the **Setup** tab (or tap **AI Provider & Model** in the `+` menu).
2. Supports **15+ provider presets** including Google Gemini, OpenAI,
   Anthropic Claude, NVIDIA NIM, OpenRouter, Groq, DeepSeek, Mistral,
   Together, Fireworks, xAI Grok, Perplexity, Cohere, CLoD, and **Custom**
   OpenAI/Anthropic/Gemini-compatible endpoints (`https://host/v1`).
3. Optionally expand **Paste Configuration / Auto Detect** to paste JSON,
   JS/Python SDK snippets, `.env`, or `curl` commands (parsed locally with
   pure regex -- never executed or logged).
4. Search providers/models, auto-discover `/models` or type a custom Model ID,
   enter your API key (stored in Android Keystore AES-256-GCM), and tap
   **Connect & Test**.
5. Tune **Adaptive Settings** (`Depth Sensitivity`, `Adaptation Speed`,
   `Response Detail Preference`: `Compact` / `Normal` / `Deep`) and view live
   diagnostics.


4. WHAT'S NEW IN THIS BUILD
---------------------------
- **Unified ChatComposer:** Single parent composer housing attachment previews
  (horizontally scrollable on 360dp screens), multiline text input, inline Mic
  voice-to-text, anchored `+` popover (**Camera**, **Photos**, **PDF / TXT /
  JSON**, **Date & Time**, **Birth Natal**, **AI Provider & Model**, **Quick
  Actions**), and Send/Stop controls with zero duplicate floating dock.
- **Date-Change Stale-State Fixes:** Clears cached 24h Sky timeline on
  `state_sync`, `final`, and `api/birth_chart` commits; auto-refreshes active
  24h Sky view on manual time/position/stream updates; resets Setup dirty state
  after committed saves while preserving genuinely unsaved edits; invalidates
  Web Insights cache on `current_date`, `current_time`, `current_timezone`, or
  `natal_input` changes inside the same session.
- **Optimistic UI, CLS Stability & Transitions:** Immediate feedback with
  rollback on error, stabilized scroll anchoring, and reduced-motion-aware
  page transitions.


5. SYSTEM REQUIREMENTS & TIPS
-----------------------------
- Device Architecture : ARM64 (`arm64-v8a`)
- Operating System    : Android 8.0 (Oreo, API 26) or newer (target Android 15)
- Updating            : Install directly over the previous release build to
                        preserve saved charts, chats, and Keystore API keys.
- Permissions         : Grant Camera, Microphone, or storage access when
                        prompted for attachments, voice input, or PDF export.
================================================================================
