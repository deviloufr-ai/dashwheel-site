# dashwheel-site

The Dashwheel website: a static landing page and the privacy policy. Plain HTML and CSS, so there is nothing to build. Hosted for free on Cloudflare Workers (static assets, no code).

## Files

Everything the site serves lives in `public/`:

- `index.html`: the landing page
- `privacy.html`: generated from the app repo's `docs/play/PRIVACY_POLICY.md`. Don't edit it by hand.
- `styles.css`: shared styles
- `img/`: raw screenshots from the K706 (app repo `tools/marketing/video/raw`), WebP. Avoid shots with the owner's Waze places, plate/VIN or real album covers.
- `404.html`, `_headers`: not-found page and caching headers

`wrangler.jsonc` tells Cloudflare to serve `public/` as is.

## Update the privacy policy

Edit `docs/play/PRIVACY_POLICY.md` in the app repo, then:

```bash
python tools/build_privacy.py "D:/android car launcher/docs/play/PRIVACY_POLICY.md"
```

## Preview locally

```bash
python -m http.server 8765 --directory public
```

Then open http://localhost:8765.

## Put it online (one time)

1. In the Cloudflare dashboard: **Create app → Continue with GitHub**, pick `dashwheel-site`.
2. Keep the defaults (deploy command `npx wrangler deploy`, no build command) and click **Deploy**.

The site appears at `https://dashwheel.<account subdomain>.workers.dev`. Every push to `main` deploys again.

## Afterwards

- Set the Play Console privacy policy URL to the site's `/privacy.html` (both apps).
- Point the app repo's README and the store listings at the site.
- When the Play listing goes live, replace the "Coming soon" card in `index.html` with the Play Store link.
- Own domain later: the Worker's Settings → Domains & Routes. The `workers.dev` address keeps working.
