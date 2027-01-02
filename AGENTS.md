# Camela Toe Website Agent Instructions

## Mandatory automatic resume preflight (2026-10-19)

On startup/resume, every user goal Resume, compaction recovery and automatic
continuation after a checkpoint, freshly read current applicable root/worktree
`AGENTS.md`, workflow/routing and required safety rules, plus the latest matching
goal-specific handoff, before substantive work. No user reminder is required.
Follow `docs/CODE_REVIEW_WORKFLOW.md#automatic-resume-preflight-2026-10-19`
for checkout/source reconciliation, missing or stale handoffs and the small
in-place private receipt. A user Resume continues only that goal's existing
scope; saving this rule grants no resume or new action authority. Preserve all
gates and schedules. This is agent behavior, not a verified platform hook.

## Context discipline and handoffs (2026-10-19)

Follow `docs/CODE_REVIEW_WORKFLOW.md` under “Context discipline and handoffs (2026-10-19)”. Keep private task notes outside this tracked public repository. Existing chats adopt the rule on their next instruction reread; they do not hot-reload.

## Project Role

- This repository is the standalone public website project for
  `https://camelatoe.com`.
- The public source lives in `site/`.
- Production hosting is Cloudflare Pages project `camela-toe`.
- The canonical GitHub repository is
  `https://github.com/ludek88/cemelatoe-pages`.
- The expected local checkout is
  `/Users/maciej/Documents/cemelatoe-pages`.

## Related Content-Automation Project

- The private content and publishing automation repository is
  `https://github.com/ludek88/cemelatoe`.
- Its expected sibling checkout is `/Users/maciej/Documents/cemelatoe`.
- Shared Camela skills are version-controlled only in the private sibling at
  `../cemelatoe/.agents/skills`. Install them from that repository with
  `scripts/install_project_skills.py` so Codex can discover the same workflows
  while working in this public website repository on macOS or Windows. Do not
  duplicate skill source in this public repository.
- Before changing automation, providers, publishing, Telegram, scheduling,
  Fanvue, Instagram, Hedra, ElevenLabs, or Affogato behavior, read the sibling
  repository's `AGENTS.md` and make the change there.
- When one user request genuinely spans both projects, inspect both instruction
  files and use separate commits, tests, and direct pushes to each repository's
  `main`. Do not create a pull request unless the user explicitly asks for one.
- Never copy `.env`, runtime files, provider tokens, API keys, browser sessions,
  or private media between repositories.

## Coding-Agent Model Routing

For every stage, follow `docs/CODE_REVIEW_WORKFLOW.md` automatically. Use supported
model-specific dispatch without repeated manual selector requests; preserve user
overrides and distinguish the routed agent from the unchanged parent selector.
Route clear, bounded, low-risk simple or repetitive work, including safe small
documentation edits and obvious mechanical code edits, to GPT-6 Luna / medium.
Escalate ambiguity, behavior changes, nontrivial debugging and cross-cutting
work to GPT-6.1 Sol / medium; retain the documented Sol / high and Astra / high
routes and all existing publishing, credential and durable-state review gates.
Shared Camela skills remain owned by the private sibling.

## Routing Rules

- Website pages, HTML, CSS, public images, SEO, structured data, robots,
  sitemap, legal pages, website redirects, and website deployment belong here.
- Content generation, social captions, comments, collaborators, media
  workflows, provider clients, schedulers, Telegram controls, and social
  publishing belong in the sibling `cemelatoe` repository.
- If the user starts in the wrong project, continue in the correct sibling
  checkout when it exists instead of duplicating the feature.
- Keep cross-project references repo-relative where possible and document any
  changed interface or deployment assumption in both projects.

## Website Defaults

- Lead public About and profile copy with Camela Toe's mission: full-body
  acceptance, natural confidence, and the freedom to feel comfortable in your
  own skin, expressed through playful glamour, fitness, and fashion.
- Do not describe Camela publicly as a `fictional Krakow persona`, `virtual
  creator`, or `fake creator`, and do not lead ordinary profile copy with AI
  terminology. Use creator-project or brand framing when identity context is
  necessary, never invent a verified human biography, and keep any legally or
  platform-required disclosure accurate.
- Do not label ordinary public images, captions, profiles, or editorial copy as
  `AI-assisted` or `AI-generated`. Mention AI only when disclosure is legally or
  platform-required, or when the user explicitly asks for that context.
- Prefer `Body-positive fashion and creator content` for broader public brand
  summaries.
- Use the Camela brand account for Search Console and related website services;
  never use a NailedIT Games account.
- Keep `camelatoe.com` canonical. `www.camelatoe.com`, `camelatoe.pl`, and
  `www.camelatoe.pl` are redirect-only aliases.
- Keep the `pages.dev` mirror out of search results.
- The homepage Facebook button intentionally points to the Kamila Palec profile via ID 558918060640371 (`https://www.facebook.com/558918060640371`) per the owner (Nov 19, 2026) and must not be changed to the Page.
- As of 2026-11-28, the public brand entity is one Person,
  `https://camelatoe.com/#camela`. Every embedded copy of that node uses the
  same `sameAs` list, in this order: Instagram
  `https://www.instagram.com/cemelatoe/`, Facebook
  `https://www.facebook.com/558918060640371`, Fanvue
  `https://www.fanvue.com/camela_toe`, Telegram `https://t.me/camela_toe`.
  Homepage `WebSite.publisher` references that `@id`. Guide Article publishers
  are that Person, and each Article is part of `https://camelatoe.com/#website`.
  The homepage official-links line says camelatoe.com is the official website
  and names the official profiles in plain text, without new social hrefs.
  Do not add a second analytics beacon. Real-user data for camelatoe.com is
  Cloudflare Web Analytics on the Pages site `camela-toe.pages.dev +2`
  (site tag `50fda26f166440189ad237f54d0284db`). The separate automatic-setup
  site named `camelatoe.com` shows 0 and is not the one to read.
- Validate with `python3 scripts/validate_site_seo.py` before deployment.
- As of 2026-12-05, `/camel-toe/` is the clothing overview;
  `/camel-toe/meaning/` answers the definition query; `/camel-toe/leggings/`
  owns seam and gusset detail; `/camel-toe/swimwear/` owns swimsuit and bikini
  fit, including lining, wet fabric, rise, ties, and care. Search Console for
  November 6–December 3, 2026 showed the leggings guide as the best performer
  and swimwear queries served only by the hub, so that review added this one
  swimwear URL. The meaning page stays in place. Do not add another URL in
  this cluster until a later review shows a query the current pages do not
  answer. The 2027-02-20 owner targets are in `docs/WEBSITE_SEO_PLAN.md` and
  are not a ranking promise.
- As of 2026-12-12, `/camel-toe/leggings/` is the deepened leggings fit
  guide: rise, center-front seam versus gusset, fabric weight, compression,
  sizing and length, a squat test, yoga, running, gym notes, and a visible
  FAQ that matches the FAQPage data. Search Console for the 28 days ending
  2026-12-10 showed that URL at about position 10 for camel toe leggings
  queries (141 impressions, position 10.1, CTR 1.4%). The title may lead
  with that query and must keep the suffix `| Camela Toe`. The canonical
  URL stays `https://camelatoe.com/camel-toe/leggings/`. Sitemap `lastmod`
  for that URL is 2026-12-12. `/camel-toe/swimwear/` stays in the sitemap.
  No new URL was added. This is not a ranking promise.
- As of 2026-12-19, `/camel-toe/jeans/` is the jeans, denim shorts, and
  tailored-trousers fit guide: rise, J-stitch fly seam, felled seams,
  dressing-room checks, and practical adjustments. The hub at `/camel-toe/`
  now points to that URL for jeans and trousers, and still owns one-piece
  performance clothes. Sitemap `lastmod` for `/camel-toe/jeans/`, `/`, and
  `/camel-toe/` is 2026-12-19. This is not a ranking promise.
- As of 2026-12-26, `/camel-toe/how-to-prevent/` is the practical
  how-to-prevent checklist: seams and gussets, rise, fabric weight,
  underwear and liners, dressing-room movement, and quick adjustments.
  The requested longer title exceeded the validator’s 65-character limit,
  so the published title is
  `How to Prevent Camel Toe: Fit, Fabric, Seams | Camela Toe`. The
  canonical URL stays `https://camelatoe.com/camel-toe/how-to-prevent/`.
  The homepage official-links copy now mentions that Camela Toe is also
  searched as CamelaToe, while keeping the required official-links
  snippets and the existing social hrefs. Sitemap `lastmod` for the new
  URL and every edited canonical page is 2026-12-26. This is not a
  ranking promise.
- As of 2027-01-02, no new guide URL was added. `/camel-toe/swimwear/`
  leads with swimsuit and bikini fit, `/camel-toe/leggings/` names
  leggings and yoga pants, and `/camel-toe/jeans/` keeps the jeans query
  with denim. Titles stay 50–60 characters with the `| Camela Toe`
  suffix. The homepage Person and WebSite `alternateName` lists include
  `Camela Toe`, `CamelaToe`, and `camelatoe`, and the homepage has one
  visible `camelatoe` mention. The Facebook button stays
  `https://www.facebook.com/558918060640371`. Sitemap `lastmod` for
  every canonical page is 2027-01-02. This is not a ranking promise.
- Recurring SEO editorial work is orchestrated from the private sibling
  repository. After the website diff passes validation and safety review,
  commit it directly to local `main` and push `origin main` without
  force-pushing. Create a pull request only when the user explicitly asks for
  one, and publish at most one new article per weekly run.
- Every new indexable article must add a canonical sitemap entry, useful
  bidirectional internal links, original people-first copy, first-party social
  preview imagery, and valid Article/Breadcrumb structured data. The validator
  discovers indexable `index.html` pages automatically and requires the sitemap
  to match them exactly.
- Deploy manually with
  `npx --yes wrangler pages deploy site --project-name camela-toe --branch main`
  or use `.github/workflows/deploy-site.yml` after this repository has its own
  Cloudflare GitHub Actions secrets.
- Do not enable a second automatic production deployment system unless it is
  intentional.

## Safety

- This repository is public. Do not commit personal account identifiers,
  Cloudflare account IDs, DNS verification tokens, secrets, cookies, or
  operational credentials.
- Keep the site public-safe, body-positive, non-graphic, and truthful without
  inventing a verified real-world biography or human identity.
- Do not automate bulk outreach, paid links, reciprocal-link schemes, comment
  backlinks, directory spam, or fabricated citations. Automated link research
  may prepare a private opportunity report and personalized drafts, but sending
  outreach requires explicit operator approval.
