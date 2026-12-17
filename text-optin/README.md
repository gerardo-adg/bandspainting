# B&S Painting Inc — A2P text opt-in site

Separate Netlify site used only for GoHighLevel A2P 10DLC review and chat-widget text opt-ins.
It must stay separate from the ad landing page: no forms, no quiz, no links to the funnel.

- Edit business details in `build.py` (`BIZ`), then run `python3 build.py`.
- Deploy only: `index.html`, `privacy.html`, `terms.html`, `logo.png`, `favicon.ico`
  (Netlify → Add new site → Deploy manually → drop the zip).
- In GHL, point the chat widget's "See terms" / "privacy policy" links and the Business Profile
  website at this site, and keep it live and unchanged after approval.
