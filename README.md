# Bachat Setu — salary & savings planner

Write your **monthly salary**, then add **every category you spend on** one by one (as many as you want),
add **loans/EMIs**, and see instantly: total spending, how much you can save, a clean bar chart of where the
money goes, and a **free AI coach** that reviews your plan and tells you how to improve it.

28 languages · 140+ currencies · works offline · installs like an app.

## The flow

1. **Set up** — name + age (top-right has language & currency, before you even start).
2. **Salary** — your monthly take-home salary. Editable any time.
3. **Add category** → pick from 11 normal categories (Grocery, Food & dining, Rent/Home, Transport, Bills,
   Shopping, Health, Education, Entertainment, Savings & investment, Other/custom) → enter the amount →
   saved. The **Add category** button is right there again, so you can repeat it as long as you like.
   "Other" lets you type a custom category name.
4. **Add loan / EMI** → pick loan type → EMI, total months, months already paid, optional interest % →
   total payable, months left, loan amount & interest (approx.), and what % of salary the EMI eats.
5. **Results** appear live: total spending, "you can save", saving rate, total EMI,
   a **bar chart per category as a share of salary** (with a recommended marker per category),
   and a **Salary vs Spending vs Savings** comparison chart.
6. **AI money coach** — one tap. Reviews the plan in your language and gives concrete numbers.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The whole app, self-contained (inline CSS + JS + data). Open it directly or host it. |
| `api/advice.js` | Serverless function `POST /api/advice` — the only place the AI key lives. |
| `manifest.webmanifest`, `sw.js`, `icon*.svg` | PWA install + offline shell. |
| `src/styles.css` | Stylesheet source. |
| `src/currencies.js` | 140+ world currencies (indicative rates, base USD). |
| `src/i18n.js` | 28 languages: list + strings (English + 10 Indian languages). |
| `src/i18n-world.js` | Strings for the remaining 17 world languages. |
| `src/app.js` | App logic: onboarding, category loop, EMI math, charts, AI call. |
| `src/index.template.html` | HTML source with inlining slots. |
| `build.py` | Bundles `src/` → `index.html`. Run `python3 build.py` after editing `src/`. |

## Languages (28)

English · हिन्दी · বাংলা · தமிழ் · తెలుగు · मराठी · ગુજરાતી · ಕನ್ನಡ · മലയാളം · ਪੰਜਾਬੀ · اردو ·
Español · Français · Deutsch · Português · Italiano · Nederlands · Русский · العربية · فارسی · 中文 ·
日本語 · 한국어 · Bahasa Indonesia · Türkçe · Tiếng Việt · ไทย · Kiswahili

Arabic, Urdu and Persian switch the whole layout to right-to-left.
Adding another language = one object of ~96 short strings in `src/i18n-world.js`.

## AI coach — how the key stays hidden

The browser **never** holds an API key. It posts numbers only to `/api/advice`; that function adds the key
from environment variables and calls the model.

1. Get a free key: [OpenRouter](https://openrouter.ai/keys), [Groq](https://console.groq.com/keys) or
   [Google AI Studio](https://aistudio.google.com/apikey).
2. Add environment variables in Vercel → Project → Settings → Environment Variables:

```
AI_API_KEY=<your key>
AI_MODEL=meta-llama/llama-3.3-70b-instruct:free     # or your model
AI_BASE_URL=https://openrouter.ai/api/v1/chat/completions
AI_PROVIDER=openai                                  # or "gemini"
```

For Gemini use `AI_PROVIDER=gemini` and `AI_MODEL=gemini-2.0-flash`.
See `.env.example` for ready-made combinations.

If no key is configured (or the network is down), the app **doesn't break**: it shows a built-in
rule-based advisor (rent > 30% of salary, food > 25%, EMIs > 40% risky, savings < 20%, emergency fund, etc.)
in the selected language, labelled "Offline advice".

Privacy: only the numbers you entered (salary, category amounts, loan figures, plus your name/age) are sent,
and only when you tap the button. Everything else stays in `localStorage` on your device.

## Run locally

```bash
python3 -m http.server 8000      # static app  → http://localhost:8000
vercel dev                       # app + /api/advice with your .env.local
```

## Deploy

```bash
vercel --prod
```

or drag the folder into the Vercel dashboard. No build step, no framework — `index.html` is served as-is and
`api/advice.js` becomes a function automatically.

## Notes

- Exchange rates in `src/currencies.js` are indicative. Swap in a live rates API in `boot()` and re-render
  if you want them current — the render functions are already reactive.
- Data is per-browser (localStorage). Export/import JSON from the settings row at the bottom.
- EMI principal/interest is an approximation from the standard amortisation formula (reducing balance).
