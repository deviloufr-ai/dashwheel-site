# dashwheel-site

The Dashwheel website: a static landing page and the privacy policy. Plain HTML and CSS, so there is nothing to build. Hosted for free on Cloudflare Pages.

## Files

- `index.html`: the landing page
- `privacy.html`: generated from the app repo's `docs/play/PRIVACY_POLICY.md`. Don't edit it by hand.
- `styles.css`: shared styles
- `img/`: raw screenshots from the K706 (app repo `tools/marketing/video/raw`), WebP. Avoid shots with the owner's Waze places, plate/VIN or real album covers.
- `404.html`, `_headers`: Cloudflare Pages extras (not-found page, caching)

## Update the privacy policy

Edit `docs/play/PRIVACY_POLICY.md` in the app repo, then:

```bash
python tools/build_privacy.py "D:/android car launcher/docs/play/PRIVACY_POLICY.md"
```

## Preview locally

```bash
python -m http.server 8765
```

Then open http://localhost:8765.

## Put it online (one time)

1. Create a **public** GitHub repo named `dashwheel-site` and push this folder to it.
2. Sign up at https://dash.cloudflare.com (free plan).
3. Go to **Workers & Pages → Create → Pages → Connect to Git** and pick `dashwheel-site`.
4. Build settings: framework preset **None**, build command **empty**, output directory **`/`**.
5. Project name `dashwheel`, which gives the address `https://dashwheel.pages.dev` if that name is free.

From then on, every push to `main` updates the site within a minute.

## Afterwards

- Set the Play Console privacy policy URL to `https://dashwheel.pages.dev/privacy.html` (both apps).
- Point the app repo's README and the store listings at the site.
- When the Play listing goes live, replace the "Coming soon" card in `index.html` with the Play Store link.
- Own domain later: Cloudflare Pages → Custom domains. The `.pages.dev` address keeps working.
