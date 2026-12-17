# B&S Painting Inc — Quiz Funnel

A 3-step quiz funnel for Meta ads traffic, built with [Astro](https://astro.build). It outputs a fast static site.

## Edit the funnel
Everything you'd normally change is in **`src/site.config.ts`**: business name, service area, phone, Meta Pixel ID, webhook URL and trust points.

| What | Where |
|---|---|
| Services, questions and answers | `src/components/Quiz.astro` |
| Headline, hero and "How it works" | `src/pages/index.astro` |
| Brand colors and fonts | `src/layouts/Base.astro` (`:root`) — Gilda Display (headings), Zen Antique (spaced labels), Manrope (body), matching bandspaintinginc.com |
| Hero photos | `src/assets/photos/hero-desktop.jpg` (B&S job photo from their website) and `hero-mobile.jpg` (provided by the client team) |
| Logo | `src/assets/logo.png` |

## Run locally
```bash
npm install
npm run dev
```

## Deploy (Netlify)
Connect this repo in Netlify. `netlify.toml` already sets the build command (`npm run build`) and the publish folder (`dist`).
Leads show up under **Netlify → Forms → painting-quote**. Turn on form notifications there to get email alerts.
To send leads to GoHighLevel or Zapier as well, set `webhookUrl`.

## Tracking
- Meta Pixel `PageView` fires on load and `Lead` fires on submit (once `metaPixelId` is set).
- UTM parameters and `fbclid` are saved with each lead.

## A2P 10DLC / SMS (GoHighLevel)
Same setup as Sky Roofing:
- `/text-us` is the opt-in page: GHL chat widget (consent checkbox inside it), business details, consent line. The widget loads **only** on this page (`chat` prop on the layout).
- `/privacy` and `/terms` contain the A2P wording (no-sharing line, SMS program terms). No widget.
- Every page has the footer with legal name, address, phone, email, CSLB license and Home · Text Us · Privacy Policy · Terms & Conditions links (`src/components/SiteFooter.astro`).
- Business details live in `src/site.config.ts` and must match the EIN letter / GHL Business Profile exactly.
- `text-optin/` is a standalone fallback version of the opt-in site (separate Netlify deploy) in case GHL rejects the landing domain with "Multiple opt-ins".
