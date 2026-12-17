#!/usr/bin/env python3
"""Builds the B&S Painting Inc A2P text opt-in site (index, privacy, terms).

Every business detail lives in BIZ below and must match the IRS EIN letter and
the GHL Business Profile word for word. Edit BIZ, then run:
    python3 build.py
and deploy this folder (index.html, privacy.html, terms.html, logo.png,
favicon.ico) as its own Netlify site. Do not add forms or links to the ad
landing page.
"""
from html import escape
from pathlib import Path

BIZ = {
    "legal_name": "B&S Painting Inc",
    "street": "7568 Glacken Way",
    "city_line": "Sacramento, CA 95828",
    "phone": "(916) 868-9188",
    "email": "Bryana@bspaintinc.com",
    "license": "",  # CSLB license number, e.g. "CSLB #1234567". Shown only when filled in.
    "widget_id": "6b22d8bb68337cc8e47c3914",  # GoHighLevel chat widget
    "updated": "December 17, 2026",
}

OUT = Path(__file__).resolve().parent
B = {k: escape(v) for k, v in BIZ.items()}
TEL = "".join(c for c in BIZ["phone"] if c.isdigit() or c == "+")

CONTACT_BLOCK = f"""<address class="contact">
  <strong>{B['legal_name']}</strong><br>
  {B['street']}<br>
  {B['city_line']}<br>
  Phone: <a href="tel:{TEL}">{B['phone']}</a><br>
  Email: <a href="mailto:{B['email']}">{B['email']}</a>{'<br>' + B['license'] if BIZ['license'] else ''}
</address>"""

CONSENT_LINE = ("Text messaging is optional. Consent is not a condition of purchase. Msg frequency varies. "
                "Msg &amp; data rates may apply. Reply STOP to opt out or HELP for help. "
                'See our <a href="/privacy.html">Privacy Policy</a> and <a href="/terms.html">Terms &amp; Conditions</a>.')

CSS = """
:root{--ink:#1c1c1c;--muted:#5d6778;--line:#e4e7ed;--blue:#3d7fd1;--accent:#66a2eb}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Manrope,system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:var(--ink);background:#fff;line-height:1.65;-webkit-font-smoothing:antialiased}
header{border-bottom:1px solid var(--line);padding:12px 16px;display:flex;justify-content:center}
header img{height:58px;width:auto;display:block}
main{max-width:720px;margin:0 auto;padding:44px 20px 64px}
.eyebrow{font-family:'Zen Antique',Georgia,serif;font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:var(--blue)}
h1{font-family:'Gilda Display',Georgia,serif;font-weight:400;-webkit-text-stroke:.02em currentColor;font-size:clamp(32px,7vw,46px);line-height:1.12;margin-top:10px}
h2{font-family:'Gilda Display',Georgia,serif;font-weight:400;-webkit-text-stroke:.02em currentColor;font-size:23px;line-height:1.25;margin:34px 0 8px}
p,ul,address{margin-top:12px}
ul{padding-left:22px}
li{margin-top:6px}
a{color:var(--blue)}
.updated{margin-top:8px;font-size:14px;color:var(--muted)}
.lead{font-size:18px;margin-top:16px}
.box{margin-top:22px;padding:18px 20px;border:1px solid var(--line);border-left:3px solid var(--accent);background:#f6f8fb;border-radius:2px}
.contact{font-style:normal}
.consent{margin-top:22px;font-size:14px;color:#3d4757}
.steps{counter-reset:s;list-style:none;padding:0}
.steps li{counter-increment:s;position:relative;padding-left:38px;margin-top:12px}
.steps li::before{content:counter(s);position:absolute;left:0;top:1px;width:26px;height:26px;border-radius:50%;background:var(--ink);color:#fff;font-size:13px;font-weight:700;display:grid;place-items:center}
pre{white-space:pre-wrap;font:inherit}
footer{background:#000;color:rgba(255,255,255,.6);text-align:center;font-size:13px;padding:26px 16px 110px}
footer a{color:rgba(255,255,255,.85)}
footer p{margin-top:4px}
"""


def page(title: str, body: str, *, widget: bool = False) -> str:
    widget_tag = (f'<script src="https://widgets.leadconnectorhq.com/loader.js" '
                  f'data-resources-url="https://widgets.leadconnectorhq.com/chat-widget/loader.js" '
                  f'data-widget-id="{B["widget_id"]}"></script>\n') if widget else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="Text messaging, privacy policy and terms for {B['legal_name']}, {B['city_line']}.">
<link rel="icon" href="/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gilda+Display&family=Zen+Antique&family=Manrope:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header><a href="/" aria-label="{B['legal_name']} text messaging home"><img src="/logo.png" alt="{B['legal_name']}"></a></header>
<main>
{body}
</main>
<footer>
  <p>&copy; {B['updated'][-4:]} {B['legal_name']} &middot; {B['street']}, {B['city_line']}</p>
  <p><a href="tel:{TEL}">{B['phone']}</a> &middot; <a href="mailto:{B['email']}">{B['email']}</a>{' &middot; ' + B['license'] if BIZ['license'] else ''}</p>
  <p><a href="/privacy.html">Privacy Policy</a> &middot; <a href="/terms.html">Terms &amp; Conditions</a></p>
</footer>
{widget_tag}</body>
</html>
"""


index = f"""<p class="eyebrow">{B['legal_name']}</p>
<h1>Text Us</h1>
<p class="lead">Have a question about a painting project? Send us a text through the chat bubble at the bottom of this page and our team will text you back.</p>
<h2>How texting works</h2>
<ol class="steps">
  <li>Tap the chat bubble at the bottom right of this page.</li>
  <li>Enter your name, mobile number and message.</li>
  <li>Check the consent box and submit. We'll reply by text.</li>
</ol>
<p class="consent">{CONSENT_LINE}</p>
<div class="box">
{CONTACT_BLOCK}
</div>"""

privacy = f"""<p class="eyebrow">{B['legal_name']}</p>
<h1>Privacy Policy</h1>
<p class="updated">Last updated: {B['updated']}</p>
<p>This Privacy Policy explains how {B['legal_name']} ("we," "us," "our") collects, uses and protects information you provide when you contact us, including through the chat widget and text messaging on this website.</p>
<h2>Information we collect</h2>
<p>When you contact us through the chat widget, by text, phone or email, we collect the information you choose to give us, such as your name, mobile phone number, email address and the details of your request.</p>
<h2>How we use your information</h2>
<ul>
  <li>To respond to your questions and requests</li>
  <li>To send quote follow-ups, appointment scheduling and reminders, project updates and customer service replies</li>
  <li>To send occasional promotional offers if you have opted in to receive text messages</li>
  <li>To operate and improve our services and to comply with the law</li>
</ul>
<h2>Text messaging (SMS)</h2>
<p>If you opt in through the chat widget on this website, we will send text messages to the mobile number you provide. Message frequency varies. Message and data rates may apply. Reply STOP to opt out at any time, or HELP for help.</p>
<p class="box">No mobile information will be shared with third parties or affiliates for marketing or promotional purposes. Text messaging originator opt-in data and consent will not be shared with any third parties, except service providers that help us deliver messages to you.</p>
<h2>How we share information</h2>
<p>We do not sell or rent your personal information. We share it only with service providers that help us operate our business and deliver messages to you, and only as needed to provide those services, or when required by law.</p>
<h2>Data security and retention</h2>
<p>We use reasonable safeguards to protect your information and keep it only as long as needed for the purposes above or as required by law.</p>
<h2>Your choices</h2>
<ul>
  <li>Reply STOP to any text message to stop receiving texts.</li>
  <li>Contact us to access, correct or delete your information.</li>
  <li>California residents may have additional rights under the California Consumer Privacy Act (CCPA). We do not sell or share personal information as those terms are defined by the CCPA.</li>
</ul>
<h2>Children's privacy</h2>
<p>Our services are not directed to children under 13, and we do not knowingly collect information from children.</p>
<h2>Changes to this policy</h2>
<p>We may update this policy from time to time. The date at the top shows when it was last updated.</p>
<h2>Contact us</h2>
{CONTACT_BLOCK}"""

sms_terms = f"""Program name: {B['legal_name']} Text Messages
What you'll receive: quote follow-ups, appointment scheduling and reminders, project updates, customer service replies, and occasional promotional offers.
How you opt in: by entering your name and phone number in the chat widget on this website, checking the consent box, and submitting. Consent is not a condition of purchase.
Message frequency: varies.
Cost: Message and data rates may apply.
Opt out: Reply STOP to any message. You will receive one confirmation and no further texts.
Help: Reply HELP, or call <a href="tel:{TEL}">{B['phone']}</a> or email <a href="mailto:{B['email']}">{B['email']}</a>.
Carriers are not liable for delayed or undelivered messages."""

terms = f"""<p class="eyebrow">{B['legal_name']}</p>
<h1>Terms &amp; Conditions</h1>
<p class="updated">Last updated: {B['updated']}</p>
<p>These Terms &amp; Conditions apply to this website and to the {B['legal_name']} text messaging program. By opting in to receive text messages, you agree to these terms.</p>
<h2>SMS program</h2>
<div class="box"><pre>{sms_terms}</pre></div>
<h2>Privacy</h2>
<p>Information you provide is handled as described in our <a href="/privacy.html">Privacy Policy</a>.</p>
<h2>Changes to these terms</h2>
<p>We may update these terms from time to time. The date at the top shows when they were last updated.</p>
<h2>Contact us</h2>
{CONTACT_BLOCK}"""

# The widget goes on every page so the opt-in is reachable wherever a reviewer lands.
(OUT / "index.html").write_text(page(f"Text Us | {BIZ['legal_name']}", index, widget=True))
(OUT / "privacy.html").write_text(page(f"Privacy Policy | {BIZ['legal_name']}", privacy, widget=True))
(OUT / "terms.html").write_text(page(f"Terms & Conditions | {BIZ['legal_name']}", terms, widget=True))
print("built index.html, privacy.html, terms.html")
