# Canary Greens Charholi: canarygreenscharholi.com

Landing site for **Canary Greens, Charholi** (Aakar Realties), Charholi (Chovisawadi), Pune. Plain HTML, CSS and vanilla JS; leads go to the shared Supabase `enquiries` table (tagged `project = "Canary Greens Charholi"`, `manager_name = "Megha Kagade"`). Built from the Skyline One Charholi generator, with its own content, images and green theme.

The repository root is the publishable site. `npm run build` copies it to `dist/` for hosts that want a build step.

## Regenerate and check

```bash
python3 scripts/make_cards.py          # share card per guide (images/blog/)
python3 scripts/gen.py                 # writes index.html and all guide / keyword / hub pages from scripts/content.py
python3 scripts/retrofit.py .          # keywords + geo meta, ?v= hashes, About/Privacy/Cookie, sitemap.xml, llms.txt, .htaccess
python3 scripts/qa.py "Canary Greens|Charholi"
PROJECT_RE="Canary Greens|Charholi" python3 scripts/audit_seo.py . https://canarygreenscharholi.com
PROJECT_RE="Canary Greens|Charholi" python3 scripts/audit_deep.py .
```
All three must pass (0 problems). Edit page copy in `scripts/content.py` (project and buying/locality guides), `scripts/extra.py` (calculators, budget and keyword pages) and `scripts/content_more.py` (longer sections); structure is in `scripts/gen.py`. Never edit generated HTML by hand. Site settings (project name, developer, manager, WhatsApp number, Supabase) are in `js/config.js`.

`scripts/make_images.py` rebuilt every image from the six renders and the unit plans cropped from the brochure (see its docstring). The render order is entrance, tower, frontage, wide towers, podium aerial, garden aerial.
`scripts/make_gallery_small.py` then derives the 480 and 640 px gallery variants from the 1360 px files.

## Source of facts
The sales message (name, domain, manager, number, configurations, starting prices, legacy figures) and the developer's brochure "Codename Ever Green", which is marked **"For internal sales training purposes only"**. The brochure's project name is *Codename Ever Green*; the site uses the name given by the client, Canary Greens.

## Open items (nothing below is invented; each shows on the site as "to be updated" or "on request")

| Item | Where it shows | What is needed |
|---|---|---|
| MahaRERA registration number | Added 2026-12-19: PM1261012603020, supplied by the client (not checked by us on the MahaRERA portal) | Verify on the portal and confirm which towers it covers; the number lives in `RERA_NO` in `content.py` |
| What the starred prices include | `*` notes on home, price list, cost-sheet guide | Confirm whether the starting prices are all-inclusive, then remove the "inclusions to be confirmed" wording |
| Possession date | Possession guide, FAQ | Date as per RERA |
| Site address and map pin | Location section ("to be updated") | Exact address and pin; then add `geo.position`/ICBM to `retrofit.json` and set `MAP_LINK`/`MAP_EMBED` in `content.py` |
| 4 BHK details | "On request" | Carpet area and price |
| Saleable areas | Not stated (brochure gives carpet only) | Only if the client wants them shown |
| Brochure permission | Unit plans (4) and facts come from a brochure marked internal | Written permission, or replace `images/plan-*` with approved plans |
| Renders | The six renders supplied by the client | Confirm they may be published |
| Logo | `images/logo/*` is a **placeholder wordmark** drawn for this site, not the official logo | Official logo files |
| Developer logo | Not shown | Aakar Realties logo, if wanted |
| Manager email | `DEFAULT_MANAGER_EMAIL` empty | Megha Kagade's email |
| Analytics IDs | `GA4_ID`, `GTM_ID`, `META_PIXEL_ID` placeholders in `js/config.js` | IDs |
| `sameAs` social profiles | Not in JSON-LD | Profile URLs |
| Policy pages | About, Privacy, Cookie | Lawyer review |

Travel times on the site are the brochure's; the mode of travel is not stated, and the site says so.

## Deploy
Hostinger static hosting from this repo's `main` branch (see the realestate-website-checklists repo). Add the domain, then in Search Console verify by DNS TXT and submit `sitemap.xml`. Do not deploy until the open items above are acknowledged by the client.
