# Camela Toe SEO Goal and Operating Plan

Last updated: 2027-01-02

## North-star goal

Build `https://camelatoe.com` into the clearest official source for the Camela
Toe brand and a genuinely useful, body-positive source for the search topic
“camel toe.”

Ranking first for the exact generic phrase is a long-term stretch goal. That
result is dominated by established dictionaries and reference sites, so the
practical sequence is:

1. Rank first for the exact brand name `Camela Toe`.
2. Earn visibility for specific questions such as `what does camel toe mean`
   and `camel toe in leggings`.
3. Expand authority and qualified search traffic before treating the generic
   head term as a realistic primary KPI.

No ranking is guaranteed. Success depends on indexing, usefulness, authority,
competition, and continued editorial work—not a one-time technical score.

Owner target recorded on 2026-11-19, still without a ranking promise: by
2027-02-20, 50 or more Google clicks in a month, every canonical page indexed,
and a top-10 result for `camel toe meaning`. Treat that as the scoreboard for
later reviews. It is not evidence that a content change will produce it.

Milestone 1 was recorded as achieved on 2026-12-22 against the first-milestone
scoreboard above. That record is a dated owner note, not a ranking promise
and not a claim that a later edit will hold those positions.

Phase 2 targets, still without a ranking promise, are due by 2027-03-31 and
follow the later-milestone column: maintain 95%+ of canonical pages indexed,
keep working toward brand position 1, sustain non-brand impression growth,
and reach 20 or more qualified long-tail queries in the top 10.

## Implemented foundation

- One canonical origin: `https://camelatoe.com`.
- Self-referencing canonical and Open Graph URLs on indexable pages.
- Public positioning leads with full-body acceptance, natural confidence, and
  the freedom to feel comfortable in your own skin. Avoid `fictional Krakow
  persona`, `virtual creator`, `fake creator`, and AI-led ordinary profile
  copy. Use creator-project or brand framing instead of inventing a verified
  human biography.
- A real crawler-readable `robots.txt` and XML sitemap.
- A real `404.html`, preventing unknown URLs from returning homepage content.
- `noindex` on legal utility pages and the `camela-toe.pages.dev` mirror.
- `WebSite`, `ProfilePage` (homepage `mainEntity` is one `Person` `@id`
  `https://camelatoe.com/#camela`), `Article` (publisher is that same Person;
  the author stays Camela Toe Editorial), `BreadcrumbList`, and appropriate
  FAQ structured data.
- A topic hub plus five independently useful supporting guides. The
  swimwear guide was added on 2026-12-05. The leggings guide was deepened
  on 2026-12-12. The jeans guide was added on 2026-12-19. The
  how-to-prevent guide was added on 2026-12-26. Meaning, leggings,
  swimwear, jeans, and how-to-prevent each answer a different question.
- Descriptive internal links between the creator profile, topic hub, definition,
  and leggings guide.
- A 1200×630 social-sharing image. Other pages may use a different preview
  size; declared Open Graph dimensions are checked against that file.
- `scripts/validate_site_seo.py` enforced by the website deployment workflow.

## Immediate external setup

These are account/dashboard actions and must be checked after every domain or
hosting migration. The initial setup was completed on 2026-07-23:

1. **Google Search Console**
   - Domain property for `camelatoe.com`: **verified**.
   - Sole verified owner: **the Camela brand Google account**. Never use a
     NailedIT Games account for Camela website or search services.
   - Google DNS TXT verification for the Camela account: **installed through
     Cloudflare authorization**.
   - Previous non-Camela access and DNS token: **removed; 0 unused ownership
     tokens remain**.
   - `https://camelatoe.com/sitemap.xml`: **submitted successfully; 4 pages discovered**.
   - Initial indexing requests: **submitted for the homepage and all 3 guides**.
   - Profile page structured data: **1 valid item and 0 invalid items**. On
     2026-07-25, Search Console marked the previous invalid datetime issues for
     both `dateCreated` and `dateModified` as **Passed**. The live homepage was
     rechecked and still exposes full ISO 8601 values with explicit `+02:00`
     offsets.
   - Do not repeatedly resubmit unchanged pages.
2. **Canonical hostname**
   - Cloudflare Redirect Rule is **active** so
     `https://www.camelatoe.com/*` returns a permanent redirect to
     `https://camelatoe.com/*`, preserving path and query string.
   - Keep the existing `.pl` redirect aliases pointed at the `.com` apex.
3. **Measurement**
   - Cloudflare Web Analytics: **enabled for the `camela-toe` Pages project
     and activated by a production deployment on 2026-07-23**.
   - The live `https://camelatoe.com/` response was verified to contain
     Cloudflare's injected analytics beacon.
   - As of 2026-11-28, read real-user data for camelatoe.com on the Pages
     site `camela-toe.pages.dev +2` (site tag
     `50fda26f166440189ad237f54d0284db`). The separate automatic-setup site
     named `camelatoe.com` shows 0 and is not the one to read. Do not add a
     second analytics beacon.
   - Record Search Console queries, pages, countries, clicks, and impressions
     monthly. Cloudflare request counts are not a substitute for search data.

## November 19, 2026 indexing and snippet pass

Search Console for the 28 days ending 2026-10-21 showed 3 clicks, 212
impressions, a 1.4% click-through rate, and an average position of 43. The
meaning guide accounted for 166 impressions on “camel toe meaning” style
queries. The homepage and leggings guide were indexed. `/camel-toe/` had been
“Discovered – currently not indexed” since 2026-07-25 and had not been crawled,
even though it was in the sitemap and a live test said it could be indexed.

What changed, and why:

- The hub at `/camel-toe/` is now the clothing overview: garment differences,
  a swimwear section (lining, one-piece torso length, and wet fabric), and a
  chooser that points to the definition, the leggings guide, and Camela’s
  profile. It was already a real article, but it overlapped the meaning page
  and its description promised swimwear the body did not cover. The visible
  FAQ now matches the FAQ structured data. `lastmod` and `dateModified` are
  2026-11-19.
- `/camel-toe/meaning/` now leads the title and meta description with the
  query and the definition, which is the page earning those impressions.
  Dictionary dates were rechecked the same day against Merriam-Webster (1988,
  resemblance to a camel’s split toes), Dictionary.com (written record
  1995–2000 for the one-word form), and Cambridge. An author box links to
  `/#about`. No ranking outcome is claimed for the new title.
- `/camel-toe/leggings/` adds a compressed WebP diagram of a center-front seam
  beside a gusset / smoother front, and states that a gusset and a seamless
  front are different patterns. The FAQ text is visible on the page.
- The homepage links to all three guides from the navigation, the about note,
  a new guides section, and the footer, so the unindexed hub is not only a
  sitemap URL. Homepage `lastmod` had stayed at 2026-08-29 after later edits;
  it is now 2026-11-19, the date of this content change.
- No new URL was added. The plan says to improve a page Google has not indexed
  before creating more pages, and the only query cluster with real impressions
  already has a page. Swimwear and “how to avoid it” are covered on the hub
  and the leggings guide instead of a fourth article that would compete for
  the same small crawl.
- `camela-author.webp` is the author portrait on the three guides, including
  `ImageObject` author data. The guides keep the existing social preview
  images. Both new files are WebP and well under 80 KB. New guide styles live
  in `content-20261119.css`, loaded after the existing stylesheet, because
  `/assets/*` is cached as immutable.
- The validator now requires a `YYYY-MM-DD` sitemap `lastmod`, a
  `BreadcrumbList` on every indexable page except the homepage, visible FAQ
  text that matches FAQ structured data, and real local image files with
  integer dimensions.

After deployment, request indexing in Search Console for the changed URLs,
hub first. Do not resubmit a URL that has not changed again.

## November 21, 2026 definition page

Search Console for the 28 days ending November 19, 2026 (October 23–November 19)
showed 0 clicks, 254 impressions, and an average position of 42.8. All four
canonical URLs were indexed. `/camel-toe/` was crawled on November 19 after
the previous guide update. The demand is still almost entirely definitional,
and the meaning page ranks poorly: 211 impressions at an average position of
50.5. Query rows included “camel toe meaning” (26 impressions, position 71),
“camel toe definition” (25, position 83), “what is a camel toe” (11, position
83), “what is camel toe” (10, position 79), “what is cameltoe” (6, position
79), “camel toe” (5, position 77), “what does cameltoe mean” (3, position 57),
“camel toe slang” (3, position 70), “what are cameltoes” (3, position 74), and
“what is a cameltoe” (3, position 77). Brand misspellings already rank well
and still have 0 clicks, including “camila toe” at 3.8, “cameotoe” at 7.4,
“camellto” at 8, “camilla toe” at 4, and “camela toe” at 10. The homepage had
42 impressions at position 4.6.

What changed, and why:

- `/camel-toe/meaning/` now opens with a direct definition of about fifty
  words, then answers the slang use, the sourced name history, respectful
  wording, why the outline happens, and what a wearer can compare if they want
  to change it. The clothing sections stay short and link to `/camel-toe/` and
  `/camel-toe/leggings/` so this page does not replace those guides. The title,
  canonical URL, and meta description from November 19 are unchanged, so that
  snippet test can still be measured. `dateModified` and sitemap `lastmod` are
  2026-11-21.
- Dictionary wording was checked again on November 21, 2026 against
  Merriam-Webster (informal; 1988; resemblance to a camel’s two split toes;
  entry last updated February 24, 2026), Dictionary.com (slang headword
  cameltoe; written record 1995–2000; resemblance to a camel’s foot), and
  Cambridge (informal; tight trousers or underwear; a catsuit example). The
  citations now follow those entries more closely, including the dictionaries’
  references to women’s clothing. Spelling variants are stated once. No new
  etymology was added.
- The visible FAQ uses question forms from the query list: what a camel toe
  is, whether it is slang, why it is called that, whether saying it is rude,
  why it happens, and how to avoid it. FAQPage and DefinedTerm JSON-LD repeat
  visible sentences exactly. BreadcrumbList was already present.
- The homepage and the hub link to the meaning page with descriptive anchors.
  The homepage meta description now leads with Camela Toe’s name and the
  body-positive mission, for people who searched the brand. The homepage title
  is unchanged. No new URL was added: the indexed hub still should not gain a
  competing article while the definition page is where the impressions are.

This update does not promise a ranking or a click-through change. After
deployment, request indexing for the meaning page, the hub, and the homepage.
Do not resubmit `/camel-toe/leggings/`, which did not change.

## November 26, 2026 homepage performance and profile schema

No new URL, and no guide title or meta description changed. This pass only
reduces homepage transfer size and makes the profile entity match the official
links already on the page.

What changed, and why:

- `camela-social-card.png` stays a 1200×630 PNG and went from 501,472 bytes to
  130,731 bytes (`pngquant --quality=90-100 --speed 1 --strip`). The homepage
  now declares `og:image:width`, `og:image:height`, `twitter:image:width`, and
  `twitter:image:height` as 1200 and 630.
- The six homepage JPEGs (hero, yoga, home, bedroom knit, balcony, and bedroom)
  stay in place. Matching WebP files, encoded with `cwebp -q 82 -m 6`, total
  374,740 bytes, down from 824,550 bytes of JPEG. Content images use `<picture>` with a WebP source and the
  JPEG fallback, and keep their width, height, and `loading="lazy"`. The hero
  and the exclusive section use CSS `image-set()` for WebP with the JPEG
  declaration left in place for browsers that drop `image-set()`. The hero
  WebP is preloaded and is not lazy, because it is the largest contentful
  paint image.
- Homepage `ProfilePage.mainEntity` is a `Person` named Camela Toe. `sameAs`
  lists only the official profiles already linked on the page: Instagram
  `https://www.instagram.com/cemelatoe/`, Facebook
  `https://www.facebook.com/558918060640371`, Fanvue
  `https://www.fanvue.com/camela_toe`, and Telegram `https://t.me/camela_toe`.
  The description stays the existing creator-project wording. `dateModified`
  is 2026-11-26.
- Sitemap `lastmod` for `https://camelatoe.com/` is 2026-11-26. The three
  guide `lastmod` values are unchanged.
- The validator compares declared Open Graph width and height with the image
  file. `/camel-toe/leggings/` keeps its own 1200×670 preview, so the check
  does not assume every social image is 1200×630.

This does not promise a ranking or Core Web Vitals change. After deployment,
request indexing for the homepage only. Do not resubmit the three guides.

## November 28, 2026 brand entity

Search Console for October 30–November 26, 2026 showed 0 clicks, 289
impressions, and an average position of 37.8. The homepage had 52 impressions
at an average position of 9.1. Brand queries were still behind aggregators:
“camela toe” at 10.0, “camila toe” at 4.5, and “cameotoe” at 6.7. “camelatoe”
had no row. URL Inspection for the homepage said indexed, with ProfilePage
reporting 1 valid item. No title or meta description changed this week. The
November 21 and November 26 snippet tests are still in their measurement
window. No new URL was added.

What changed, and why:

- Homepage `WebSite.alternateName` is now `["Camela Toe Official",
  "CamelaToe", "camelatoe"]`, and `WebSite.publisher` is
  `{"@id":"https://camelatoe.com/#camela"}`.
- The homepage `Person` keeps the name Camela Toe and the same four `sameAs`
  URLs in the same order. `alternateName` adds `CamelaToe` and `camelatoe`.
  `ProfilePage.dateModified` is `2026-11-28T09:00:00+01:00`.
- Each guide `Article` publisher is a full copy of that Person, including
  `@id`, name, `alternateName`, description, url `https://camelatoe.com/`,
  image, and the identical `sameAs` list. There is no shared template, so
  the validator rejects a copy that drifts. `isPartOf` points at
  `https://camelatoe.com/#website`. The author stays Camela Toe Editorial
  at `https://camelatoe.com/#about`, which is the homepage
  `section id="about"`.
- Article `dateModified` values stay on the editorial dates (meaning and hub
  2026-11-21, leggings 2026-11-19). The visible “Updated” lines stay too.
  Sitemap `lastmod` is 2026-11-28 for all four URLs because the markup
  changed, including the guide JSON-LD.
- The homepage follow section has an official-links line: camelatoe.com is
  the official website, the official profiles are named in plain text
  (Instagram @cemelatoe, Fanvue camela_toe, Telegram t.me/camela_toe, and the
  Facebook profile already linked on the page). Profiles on other
  subscription or aggregator sites that are not listed on that line are not hers. No
  Instagram, Fanvue, Telegram, or Facebook `href` was added or changed.
- `scripts/validate_site_seo.py` now requires the shared Person `sameAs`, the
  WebSite publisher reference, and the Facebook URL
  `https://www.facebook.com/558918060640371` wherever Facebook appears in
  site HTML.

This does not promise that brand queries will move to position 1. After
deployment, request indexing for the homepage and the three guides so Google
can recrawl the entity markup. Do not rewrite the measured titles or meta
descriptions in that request.

## December 5, 2026 swimwear guide

Search Console for November 6–December 3, 2026 showed 8 clicks, 536
impressions, and an average position of 33.2. `/camel-toe/leggings/` was the
best performer: 75 impressions, average position 7.8, and 2 clicks. Query
rows included “cameltoe leggings” at position 8.9 and “camel toe leggings”
at 9.6. `/camel-toe/meaning/` stayed near position 51, with 280 impressions.
The hub `/camel-toe/` had 76 impressions at position 31.5. “bikini cameltoe
wikipedia” had 6 impressions at position 21.8 and was served by the hub.
There was no dedicated swimwear URL. Garment-specific practical guides are
what this site has earned clicks for, so this run added one swimwear article
instead of rewriting the measured meaning title again.

What changed, and why:

- `/camel-toe/swimwear/` is a fit guide, “Camel toe in swimwear and bikinis.”
  It explains why the outline shows in a swimsuit or bikini bottom, what to
  check when buying, small adjustments, how a one-piece differs from a bikini
  and from board shorts or a swim skirt, and how chlorine and salt water age
  a lining. The visible FAQ matches the FAQPage data. The Article publisher
  is the same Person `#camela`, with the same `sameAs` list. No ranking is
  claimed.
- The only new image is an SVG flat lay of a bikini bottom. Labels mark the
  rise, a side tie, the front seam, the front lining and gusset, and a leg
  opening. It is a garment diagram. The social preview reuses the existing
  first-party card, `camela-social-card.png`, so this page does not add a
  photograph.
- The hub’s swimwear checklist is now a short pointer to that guide, so the
  same buying notes are not published twice. The hub still owns jeans,
  one-piece performance clothes, and the clothing overview. Its
  `dateModified` and sitemap `lastmod` are 2026-12-05. The hub title and
  meta description are unchanged.
- The homepage about note, guide links, and footer link to the new URL.
  Homepage title and meta description are unchanged. Sitemap `lastmod` for
  the homepage is 2026-12-05, and `ProfilePage.dateModified` is
  `2026-12-05T09:00:00+01:00`. Meaning and leggings titles, meta
  descriptions, and sitemap `lastmod` values stay on 2026-11-28.
- `scripts/validate_site_seo.py` requires `/camel-toe/swimwear/` as an
  indexable route. The page tests check the canonical, title length, meta
  description, Article and BreadcrumbList data, FAQ text, sitemap date, and
  links from the homepage and the hub.

This does not promise a ranking or a click-through change. After deployment,
request indexing for the swimwear guide, the hub, and the homepage. Do not
resubmit the meaning or leggings guides.

## December 12, 2026 leggings guide

Search Console for the 28 days ending December 10, 2026 showed
`/camel-toe/leggings/` at 141 impressions, average position 10.1, and a
1.4% click-through rate. Query
rows included “camel toe leggings” (16 impressions, position 11.0) and
“cameltoe leggings” (15 impressions, position 9.3). The swimwear guide
added on December 5 stays the pattern for a practical garment page. No new
URL was added. The meaning title was left alone. This pass deepens the
leggings guide that already matches the query.

What changed, and why:

- `/camel-toe/leggings/` now explains why the outline shows in leggings
  (rise, center-front seam, gusseted crotch, fabric weight and opacity,
  compression, and size), how to choose a pair (gusset type, GSM as a
  shopper’s range, seamless versus seamed, high-rise fit, sizing up, and
  inseam versus front-rise length), a squat test and small fixes (seamless
  underwear, a liner, a longer top), and short notes for yoga, running, and
  the gym. The visible FAQ matches the FAQPage data. The Article publisher
  is the same Person `#camela`, with the same `sameAs` list. No ranking is
  claimed.
- The title is now “Camel Toe Leggings: Seams, Gussets, and Fit | Camela Toe”,
  so the query phrase leads and the brand suffix stays. The meta description
  leads with the same phrase and names the seam, gusset, rise, fabric
  weight, and squat test. The canonical URL is unchanged. `dateModified`
  and the visible updated line are 2026-12-12.
- The new image is an SVG flat lay of three leggings, labeled center-front
  seam, diamond gusset, and seamless front. It is a garment diagram. The
  existing photographic flat lay stays as the social preview. The older
  WebP diagram remains on the hub, which already says that drawing groups
  the smoother-front ideas. The leggings page is where those patterns are
  separated.
- The page links to the hub, the meaning guide, the swimwear guide, and
  Camela’s profile at `/#about`. Those pages already link back. Homepage,
  hub, meaning, and swimwear titles were not rewritten. Sitemap `lastmod`
  for `/camel-toe/leggings/` is 2026-12-12. `/camel-toe/swimwear/` remains
  in the sitemap at 2026-12-05. The other `lastmod` values stay put.
- Tests cover the title, description, canonical, Article and Breadcrumb
  data, FAQ text, the SVG diagram, the internal links, and the sitemap
  date.

This does not promise a ranking or a click-through change. After deployment,
request indexing for the leggings guide only. Do not resubmit the homepage,
the hub, the meaning guide, or the swimwear guide.

## December 19, 2026 jeans guide

Search Console for November 20–December 17, 2026 showed 45 clicks, 1.63K
impressions, a 2.8% click-through rate, and an average position of 28.6.
`/camel-toe/swimwear/` reached 10 clicks, 180 impressions, a 5.6%
click-through rate, and average position 12.4 in two weeks.
`/camel-toe/leggings/` was at average position 10.9 with 4 clicks.
Garment-specific fit guides remain the pages that earn clicks. Jeans,
denim shorts, high-waisted jeans, and tailored trousers had no dedicated
URL, so this run added one jeans article.

What changed, and why:

- `/camel-toe/jeans/` is a fit guide for jeans, denim shorts, and tailored
  trousers. It explains why rigid and stretch denim differ from gym
  leggings, including the felled crotch intersection, the J-stitch fly
  seam, and the usual lack of a gusset. It also covers front rise versus
  back rise, high-waisted jeans that pull up when sitting, shorts and
  trousers, dressing-room checks, and practical fixes for a pair already
  owned. The visible FAQ matches the FAQPage data. The Article publisher
  is the same Person `#camela`, with the same `sameAs` list. No ranking is
  claimed.
- The title is “Camel Toe Jeans: Rise, Fly Seam, and Denim Fit | Camela
  Toe”. The requested longer title exceeded the validator’s 65-character
  limit, so the published title keeps the query lead and the brand suffix.
  The canonical URL is `https://camelatoe.com/camel-toe/jeans/`.
- The only new image is an SVG flat lay of jeans. Labels mark a short
  front rise, a balanced front rise, the J-stitch fly seam, and the felled
  crotch intersection. It is a garment diagram. The social preview reuses
  the existing first-party card, `camela-social-card.png`.
- The hub’s jeans section is now a short pointer to that guide. The hub
  still owns one-piece performance clothes and the clothing overview. Its
  `dateModified` and sitemap `lastmod` are 2026-12-19. The hub title and
  meta description are unchanged.
- The homepage about note, guide links, and footer link to the new URL.
  Homepage title, meta description, Person schema, and social links are
  unchanged. Sitemap `lastmod` for the homepage is 2026-12-19, and
  `ProfilePage.dateModified` is `2026-12-19T09:00:00+01:00`. Meaning,
  leggings, and swimwear titles and meta descriptions stay put. Those
  pages add a Continue reading link to the jeans guide. Their sitemap
  `lastmod` values stay on the previous editorial dates.
- `scripts/validate_site_seo.py` requires `/camel-toe/jeans/` as an
  indexable route. The page tests check the canonical, title length, meta
  description, Article and BreadcrumbList data, FAQ text, the SVG diagram,
  sitemap date, and links from the homepage, the hub, and the other
  guides.

This does not promise a ranking or a click-through change. After deployment,
request indexing for the jeans guide, the hub, and the homepage. Do not
resubmit the meaning, leggings, or swimwear guides.

## December 26, 2026 how-to-prevent guide

The jeans guide answered a garment query. People also search for a practical
prevention checklist that is not limited to one cloth. This run added one
how-to-prevent article. No ranking is claimed.

What changed, and why:

- `/camel-toe/how-to-prevent/` is a practical fit guide. It covers six
  levers: front seam and gusset construction, rise and torso length, fabric
  weight and a matte finish, underwear and liners, a dressing-room movement
  check, and quick adjustments when already dressed. The visible FAQ matches
  the FAQPage data. The Article publisher is the same Person `#camela`, with
  the same `sameAs` list.
- The requested title, “How to Prevent Camel Toe: Practical Fit, Fabric, and
  Seam Guide | Camela Toe”, exceeded the validator’s 65-character limit, so
  the published title is “How to Prevent Camel Toe: Fit, Fabric, Seams |
  Camela Toe”. The query lead and the brand suffix stay. The canonical URL
  is `https://camelatoe.com/camel-toe/how-to-prevent/`.
- The only new image is an SVG garment checklist. Labels mark a center seam,
  a gusset panel, a short rise, a rise allowance, a thin sheen knit, and a
  thicker matte knit. It is a garment diagram. The social preview reuses the
  existing first-party card, `camela-social-card.png`.
- The homepage official-links copy now notes that Camela Toe, also searched
  as CamelaToe, publishes her official updates at camelatoe.com. The
  required official-links snippets, the WebSite and Person `alternateName`
  values, and the existing social hrefs stay in place. No new social href
  was added on the guides.
- Guide author boxes still link only to `/#about`. The copy now invites
  readers who want Camela’s fashion, fitness, and official links to visit
  that homepage profile.
- The homepage, the hub, and the meaning, leggings, swimwear, and jeans
  guides link to the new URL. Sitemap `lastmod` for the new page and every
  edited canonical page is 2026-12-26.
- `scripts/validate_site_seo.py` requires `/camel-toe/how-to-prevent/` as an
  indexable route. The page tests check the canonical, title length, meta
  description, Article and BreadcrumbList data, FAQ text, the SVG diagram,
  sitemap date, and links from the homepage, the hub, and the other guides.

This does not promise a ranking or a click-through change. After deployment,
request indexing for the how-to-prevent guide and the edited canonical
pages.

## January 2, 2027 snippet, links, and brand pass

Search Console for December 4–31, 2026 showed 82 clicks, 3.41K
impressions, a 2.4% click-through rate, and an average position of 31.7.
`/camel-toe/swimwear/` led with 32 clicks at position 16.5. The clothing
guides stayed around positions 11–17. Brand query “camela toe” sat at
position 2.9 with 0 clicks, and the single-word query “camelatoe” had no
row. No new URL was added. This is not a ranking promise.

What changed, and why:

- `/camel-toe/swimwear/` title is now “Camel Toe Swimsuit and Bikini Fit
  Guide | Camela Toe”. The description, Open Graph, Twitter, H1, and
  intro name swimsuits, bikinis, and bathing suits.
- `/camel-toe/leggings/` title is now “Camel Toe Leggings and Yoga Pants
  Fit | Camela Toe”. The description and H1 keep the leggings query and
  add yoga pants.
- `/camel-toe/jeans/` title is now “Camel Toe Jeans: Rise, Fly Seam,
  Denim | Camela Toe”. The description keeps the jeans lead and names
  denim shorts.
- Each garment guide, the how-to-prevent checklist, the hub, and the
  homepage link to the other cluster pages with descriptive anchors.
  The homepage guide section and the hub both link to
  `/camel-toe/how-to-prevent/`.
- Homepage `WebSite.alternateName` is
  `["Camela Toe", "Camela Toe Official", "CamelaToe", "camelatoe"]`.
  Person `alternateName` is `["Camela Toe", "CamelaToe", "camelatoe"]`
  on the homepage and in every embedded Person copy. The official-links
  line now says Camela Toe is also searched as CamelaToe or camelatoe.
  The homepage title stays “Camela Toe | Body-Positive Fashion and
  Creator Content”. Social hrefs, including the Facebook profile
  `https://www.facebook.com/558918060640371`, are unchanged.
- Sitemap `lastmod` for every canonical page is 2027-01-02.
- The validator now requires titles of 50–60 characters, descriptions of
  140–155 characters, guide-cluster cross-links, one visible homepage
  `camelatoe` mention, and the unchanged Facebook href.

After deployment, request indexing for the changed canonical URLs. Do
not treat this pass as a ranking promise.

## Editorial roadmap

### Validated direct-main weekly automation

The private `ludek88/cemelatoe` repository owns the recurring editorial
orchestration. Once per week it may inspect Search Console, the current site,
and public search results, then update an existing guide or add one supported
article in this repository.

- Do not skip solely because a legacy SEO pull request remains open; verify
  whether its content is already on `main` and avoid duplication.
- Prefer improving an existing page when it already satisfies the query intent.
- Create at most one new article in a run and no more frequently than every
  seven days.
- Require original research or a clearly useful editorial contribution; do not
  publish a rewritten summary of competing pages.
- Add the sitemap entry, bidirectional internal links, metadata, structured
  data, and an existing approved first-party image or a separately reviewed
  public-safe editorial image.
- Run `python3 scripts/validate_site_seo.py` before committing.
- Commit only the validated website diff directly to local `main` and push
  `origin main` without force-pushing. A configured `main` workflow may then
  deploy the validated source.
- Link research may create a private opportunity report and outreach drafts,
  but sending messages or creating backlinks is never automatic.

### First 30 days

- Confirm all four sitemap URLs are indexed.
- Improve any page Google chooses not to index before creating more pages.
- Publish at most one or two strong additions based on real Search Console
  queries, not guessed keyword variants.
- Link to the relevant guide from new public social posts when it naturally
  answers the post’s topic.

### Days 31–90

- Review queries with impressions but low click-through rate; rewrite titles
  and descriptions only where they better match the page.
- Add original supporting material only when it supplies new value: garment
  construction diagrams, a photographed comparison, or a reviewed glossary.
- Seek legitimate citations and mentions from relevant fashion, activewear,
  body-positive, or creator publications. Do not buy bulk backlinks,
  exchange spammy links, or automate outreach comments.

### Months 4–12

- Update existing guides when they can become materially better.
- Build topical depth around proven demand rather than publishing hundreds of
  near-duplicate pages.
- Consider Polish, German, or Turkish versions only with fluent human review,
  separate URLs, self-canonicals, and correct `hreflang`.
- Reassess the generic head-term opportunity using actual Search Console and
  competitor data.

## Scorecard

Track monthly:

| Metric | First milestone | Later milestone |
|---|---:|---:|
| Valid sitemap pages indexed | 7 of 7 | Maintain 95%+ |
| Brand query position | Top 3 | Position 1 |
| Non-brand queries with impressions | Baseline | Sustained monthly growth |
| Long-tail queries in top 10 | First 3 | 20+ qualified queries |
| Organic clicks to Fanvue/Instagram CTAs | Baseline | Positive 3-month trend |
| Technical validation | 100% pass | Pass every deployment |

Also review conversions and engaged visits. A large request count can include
bots, asset requests, or low-intent traffic and is not the north-star metric.

## Editorial guardrails

- Write for an adult reader’s question, not for a keyword density target.
- Keep public pages non-graphic, respectful, body-positive, and medically
  cautious.
- Keep identity wording accurate without making AI terminology the focus of
  unrelated public copy; retain any legally or platform-required disclosure.
- Use original text and sources only where they genuinely help verification.
- Do not publish thin location pages, spun synonyms, hidden text, doorway pages,
  or artificial link schemes.
- Review every page visually and factually before deployment.
