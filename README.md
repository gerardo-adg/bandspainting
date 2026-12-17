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

## A2P 10DLC / SMS compliance (GoHighLevel)
- `/privacy` (Privacy Policy) and `/terms` (Terms & Conditions, with the SMS program terms) are linked in the footer and the form's consent line.
- The contact step has two optional, unchecked SMS consent checkboxes (non-marketing and marketing). Every lead records `sms_consent_service` / `sms_consent_marketing` as `yes` or `no`.
- The GoHighLevel chat widget (`chatWidgetId` in `src/site.config.ts`) loads only on the Privacy and Terms pages, not on the quiz page.
- Legal page details (location, "last updated" date, email, phone) come from `src/site.config.ts`.

