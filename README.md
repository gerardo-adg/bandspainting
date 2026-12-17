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
This landing page is **not** the A2P opt-in site. GHL reviews the domain's homepage, and this one has the quiz (which collects phone numbers), so it would fail with "Multiple opt-ins".
A2P is handled by a separate text opt-in site (GHL chat widget + Privacy + Terms) deployed as its own Netlify site. Landing page leads get a phone call.
- `/privacy` and `/terms` here are general policies for the funnel, linked in the footer and the form's consent line.
- `chatWidgetId` in `src/site.config.ts` only loads on pages that pass `chat` to the Base layout; no page does right now.
