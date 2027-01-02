from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_site_seo.py"
SPEC = importlib.util.spec_from_file_location("validate_site_seo", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def write_index(site: Path, route: str, robots: str) -> None:
    target = site / "index.html" if route == "/" else site / route.strip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        f"""<!doctype html>
<html lang="en">
<head><meta name="robots" content="{robots}"></head>
<body><h1>Test page</h1></body>
</html>
""",
        encoding="utf-8",
    )


class DiscoverIndexablePagesTest(unittest.TestCase):
    def test_discovers_future_indexable_routes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            original_site = MODULE.SITE
            try:
                MODULE.SITE = Path(directory) / "site"
                write_index(MODULE.SITE, "/", "index,follow")
                write_index(MODULE.SITE, "/camel-toe/new-guide/", "index,follow")

                pages = MODULE.discover_indexable_pages()

                self.assertEqual(set(pages), {"/", "/camel-toe/new-guide/"})
            finally:
                MODULE.SITE = original_site

    def test_excludes_noindex_pages(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            original_site = MODULE.SITE
            try:
                MODULE.SITE = Path(directory) / "site"
                write_index(MODULE.SITE, "/", "index,follow")
                write_index(MODULE.SITE, "/private/", "noindex,nofollow")

                pages = MODULE.discover_indexable_pages()

                self.assertEqual(set(pages), {"/"})
            finally:
                MODULE.SITE = original_site


class SitemapAndContentContractTest(unittest.TestCase):
    def test_accepts_exact_sitemap_dates_only(self) -> None:
        self.assertTrue(MODULE.is_yyyy_mm_dd("2026-11-19"))
        self.assertFalse(MODULE.is_yyyy_mm_dd("2026-11-19T00:00:00Z"))
        self.assertFalse(MODULE.is_yyyy_mm_dd("2026-13-40"))
        self.assertFalse(MODULE.is_yyyy_mm_dd("19 Nov 2026"))

    def test_faq_answers_must_be_visible_outside_json_ld(self) -> None:
        html = """
        <script type="application/ld+json">
        {"@type":"FAQPage","mainEntity":[
          {"@type":"Question","name":"What does camel toe mean?","acceptedAnswer":{"@type":"Answer","text":"A visible clothing outline."}}
        ]}
        </script>
        <h3>What does camel toe mean?</h3>
        <p>A visible clothing outline.</p>
        """
        self.assertEqual(MODULE.faq_text_gaps(html), [])

        hidden = html.replace("<p>A visible clothing outline.</p>", "<p>Something else.</p>")
        self.assertIn("A visible clothing outline.", MODULE.faq_text_gaps(hidden))

    def test_social_dimensions_follow_each_image_file(self) -> None:
        assets = Path(__file__).resolve().parents[1] / "site" / "assets"
        social_card = assets / "camela-social-card.png"
        leggings = assets / "leggings-construction-flatlay.jpg"
        hero_webp = assets / "camela-hero.webp"
        self.assertEqual(MODULE.image_pixel_size(social_card), (1200, 630))
        self.assertEqual(MODULE.image_pixel_size(leggings), (1200, 670))
        self.assertEqual(
            MODULE.image_pixel_size(hero_webp),
            MODULE.image_pixel_size(assets / "camela-hero.jpg"),
        )
        self.assertEqual(
            MODULE.social_dimension_errors(
                "site/camel-toe/leggings/index.html",
                "og:image",
                "https://camelatoe.com/assets/leggings-construction-flatlay.jpg",
                "1200",
                "670",
            ),
            [],
        )
        mismatch = MODULE.social_dimension_errors(
            "site/camel-toe/leggings/index.html",
            "og:image",
            "https://camelatoe.com/assets/leggings-construction-flatlay.jpg",
            "1200",
            "630",
        )
        self.assertEqual(len(mismatch), 1)
        self.assertIn("1200x670", mismatch[0])

    def test_homepage_photos_keep_a_smaller_webp_sibling(self) -> None:
        assets = Path(__file__).resolve().parents[1] / "site" / "assets"
        names = (
            "camela-hero",
            "camela-yoga",
            "camela-home",
            "camela-bedroom-knit",
            "camela-balcony",
            "camela-bedroom",
        )
        webp_total = 0
        for name in names:
            jpeg = assets / f"{name}.jpg"
            webp = assets / f"{name}.webp"
            self.assertTrue(jpeg.is_file(), name)
            self.assertTrue(webp.is_file(), name)
            self.assertLess(webp.stat().st_size, jpeg.stat().st_size, name)
            self.assertEqual(MODULE.image_pixel_size(webp), MODULE.image_pixel_size(jpeg), name)
            self.assertTrue(webp.read_bytes().startswith(b"RIFF"), name)
            webp_total += webp.stat().st_size
        self.assertLess(webp_total, 450_000)
        social_card = assets / "camela-social-card.png"
        self.assertLess(social_card.stat().st_size, 200_000)
        self.assertEqual(MODULE.image_pixel_size(social_card), (1200, 630))

    def test_editorial_images_stay_compact(self) -> None:
        assets = Path(__file__).resolve().parents[1] / "site" / "assets"
        limits = {
            "leggings-construction.webp": 80_000,
            "camela-author.webp": 80_000,
        }
        for name, limit in limits.items():
            path = assets / name
            self.assertTrue(path.is_file(), name)
            self.assertLess(path.stat().st_size, limit, name)
            self.assertTrue(path.read_bytes().startswith(b"RIFF"), name)


def indexable_html() -> dict[str, str]:
    return {
        route: path.read_text(encoding="utf-8")
        for route, path in MODULE.discover_indexable_pages().items()
    }


class BrandEntityContractTest(unittest.TestCase):
    def test_live_pages_share_one_camela_entity(self) -> None:
        self.assertEqual(MODULE.entity_contract_errors_for_pages(indexable_html()), [])

    def test_live_site_passes_the_seo_contract(self) -> None:
        self.assertEqual(MODULE.validate(), [])

    def test_facebook_markup_stays_on_the_owner_profile(self) -> None:
        self.assertEqual(MODULE.facebook_markup_errors(), [])

    def test_rejects_reordered_homepage_same_as(self) -> None:
        pages = indexable_html()
        pages["/"] = pages["/"].replace(
            '"https://www.instagram.com/cemelatoe/",\n'
            '                "https://www.facebook.com/558918060640371"',
            '"https://www.facebook.com/558918060640371",\n'
            '                "https://www.instagram.com/cemelatoe/"',
            1,
        )
        errors = MODULE.entity_contract_errors_for_pages(pages)
        self.assertTrue(any(error.startswith("/") and "sameAs" in error for error in errors))

    def test_rejects_a_camela_reference_without_the_shared_same_as(self) -> None:
        pages = indexable_html()
        pages["/camel-toe/"] = """
        <script type="application/ld+json">
        {"@type":"Article","isPartOf":{"@id":"https://camelatoe.com/#website"},
         "publisher":{"@id":"https://camelatoe.com/#camela"}}
        </script>
        """
        errors = MODULE.entity_contract_errors_for_pages(pages)
        self.assertTrue(any("exactly one embedded Person #camela" in error for error in errors))
        self.assertTrue(any("Article publisher must be the shared Person" in error for error in errors))

    def test_rejects_a_homepage_without_a_website_node(self) -> None:
        pages = indexable_html()
        pages["/"] = pages["/"].replace('"@type": "WebSite"', '"@type": "WebPage"', 1)
        errors = MODULE.entity_contract_errors_for_pages(pages)
        self.assertTrue(any("exactly one WebSite" in error for error in errors))

    def test_rejects_a_website_without_the_publisher_reference(self) -> None:
        pages = indexable_html()
        pages["/"] = pages["/"].replace(
            '"publisher": {\n              "@id": "https://camelatoe.com/#camela"\n            },\n',
            "",
            1,
        )
        errors = MODULE.entity_contract_errors_for_pages(pages)
        self.assertTrue(any("WebSite publisher must reference" in error for error in errors))

    def test_rejects_a_missing_about_anchor(self) -> None:
        pages = indexable_html()
        pages["/"] = pages["/"].replace('id="about"', 'id="story"', 1)
        errors = MODULE.entity_contract_errors_for_pages(pages)
        self.assertTrue(any('id="about"' in error for error in errors))

    def test_rejects_a_different_facebook_url(self) -> None:
        html = f'<a href="{MODULE.FACEBOOK_PROFILE_URL}">Facebook</a> https://facebook.com/camelastoe'
        errors = MODULE.facebook_markup_errors({"site/index.html": html})
        self.assertTrue(any("camelastoe" in error for error in errors))
        self.assertTrue(all(MODULE.FACEBOOK_PROFILE_URL in error or "camelastoe" in error for error in errors))

    def test_rejects_titles_and_descriptions_outside_the_snippet_range(self) -> None:
        self.assertEqual(MODULE.TITLE_MIN_LENGTH, 50)
        self.assertEqual(MODULE.TITLE_MAX_LENGTH, 60)
        self.assertEqual(MODULE.DESCRIPTION_MIN_LENGTH, 140)
        self.assertEqual(MODULE.DESCRIPTION_MAX_LENGTH, 155)
        pages = MODULE.discover_indexable_pages()
        for route, path in pages.items():
            parser = MODULE.PageParser()
            parser.feed(path.read_text(encoding="utf-8"))
            self.assertGreaterEqual(len(parser.title), 50, route)
            self.assertLessEqual(len(parser.title), 60, route)
            self.assertGreaterEqual(len(parser.descriptions[0]), 140, route)
            self.assertLessEqual(len(parser.descriptions[0]), 155, route)

    def test_guide_cluster_pages_link_to_each_other(self) -> None:
        pages = indexable_html()
        sources = ("/",) + MODULE.GUIDE_CLUSTER_ROUTES
        for route in sources:
            html = pages[route]
            for cluster_route in MODULE.GUIDE_CLUSTER_ROUTES:
                if cluster_route == route:
                    continue
                self.assertIn(f'href="{cluster_route}"', html, f"{route} -> {cluster_route}")


class SwimwearGuideContractTest(unittest.TestCase):
    """The swimwear guide follows the same indexable-page contract as the others."""

    def setUp(self) -> None:
        self.pages = {
            route: path.read_text(encoding="utf-8")
            for route, path in MODULE.discover_indexable_pages().items()
        }
        self.html = self.pages["/camel-toe/swimwear/"]
        self.parser = MODULE.PageParser()
        self.parser.feed(self.html)

    def test_route_is_required_and_indexable(self) -> None:
        self.assertIn("/camel-toe/swimwear/", MODULE.REQUIRED_ROUTES)
        self.assertIn("/camel-toe/swimwear/", self.pages)

    def test_title_description_and_canonical(self) -> None:
        self.assertGreaterEqual(len(self.parser.title), 50)
        self.assertLessEqual(len(self.parser.title), 60)
        self.assertTrue(self.parser.title.endswith("| Camela Toe"))
        self.assertIn("Swimsuit", self.parser.title)
        self.assertIn("Bikini", self.parser.title)
        description = self.parser.descriptions[0]
        self.assertGreaterEqual(len(description), 140)
        self.assertLessEqual(len(description), 155)
        self.assertIn("swimsuits", description)
        self.assertIn("bikinis", description)
        self.assertIn("bathing suit", description)
        self.assertEqual(
            self.parser.canonicals,
            ["https://camelatoe.com/camel-toe/swimwear/"],
        )
        self.assertEqual(
            self.parser.og_urls,
            ["https://camelatoe.com/camel-toe/swimwear/"],
        )

    def test_schema_matches_the_other_guides(self) -> None:
        documents = MODULE.json_ld_documents(self.html)
        nodes = [node for document in documents for node in MODULE.structured_data_nodes(document)]
        types = [item for node in nodes for item in MODULE.node_types(node)]
        self.assertIn("Article", types)
        self.assertIn("BreadcrumbList", types)
        self.assertIn("FAQPage", types)
        articles = [node for node in nodes if "Article" in MODULE.node_types(node)]
        self.assertEqual(len(articles), 1)
        self.assertEqual(articles[0]["publisher"], MODULE.CAMELA_PERSON)
        self.assertEqual(articles[0]["isPartOf"], {"@id": MODULE.WEBSITE_ID})
        self.assertEqual(articles[0]["dateModified"], "2027-01-02")
        self.assertIn("Updated January 2, 2027", self.html)
        self.assertEqual(MODULE.faq_text_gaps(self.html), [])
        questions = [node.get("name") for node in nodes if "Question" in MODULE.node_types(node)]
        self.assertGreaterEqual(len(questions), 3)

    def test_internal_links_and_diagram(self) -> None:
        for href in (
            "/camel-toe/",
            "/camel-toe/leggings/",
            "/camel-toe/meaning/",
            "/#about",
        ):
            self.assertIn(f'href="{href}"', self.html)
        self.assertIn('href="/camel-toe/swimwear/"', self.pages["/"])
        self.assertIn('href="/camel-toe/swimwear/"', self.pages["/camel-toe/"])
        self.assertIn('href="/camel-toe/jeans/"', self.html)
        self.assertIn('href="/camel-toe/how-to-prevent/"', self.html)
        self.assertIn("yoga pants", MODULE.visible_text(self.html).lower())
        self.assertIn("bathing suit", MODULE.visible_text(self.html).lower())
        self.assertIn('href="/camel-toe/how-to-prevent/"', self.pages["/"])
        self.assertIn('href="/camel-toe/how-to-prevent/"', self.pages["/camel-toe/"])
        self.assertIn('id="guides"', self.pages["/"])
        homepage_guides = self.pages["/"].split('id="guides"', 1)[1]
        self.assertIn('href="/camel-toe/how-to-prevent/"', homepage_guides)
        diagrams = [
            attrs
            for attrs in self.parser.image_attrs
            if (attrs.get("src") or "").endswith("swimwear-construction.svg")
        ]
        self.assertEqual(len(diagrams), 1)
        alt = diagrams[0].get("alt") or ""
        self.assertIn("lining", alt)
        self.assertIn("front seam", alt)
        self.assertTrue(diagrams[0].get("aria-describedby"))
        svg = (MODULE.SITE / "assets" / "swimwear-construction.svg").read_text(encoding="utf-8")
        self.assertIn('role="img"', svg)
        self.assertIn("aria-labelledby", svg)
        self.assertIn("<title", svg)
        self.assertLess(len(svg.encode("utf-8")), 20_000)

    def test_sitemap_dates_follow_the_edited_pages_only(self) -> None:
        root = MODULE.ET.parse(MODULE.SITE / "sitemap.xml").getroot()
        namespace = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        lastmods = {
            (node.find("sm:loc", namespace).text or "").strip(): (
                node.find("sm:lastmod", namespace).text or ""
            ).strip()
            for node in root.findall("sm:url", namespace)
        }
        self.assertEqual(
            lastmods,
            {
                "https://camelatoe.com/": "2027-01-02",
                "https://camelatoe.com/camel-toe/": "2027-01-02",
                "https://camelatoe.com/camel-toe/meaning/": "2027-01-02",
                "https://camelatoe.com/camel-toe/leggings/": "2027-01-02",
                "https://camelatoe.com/camel-toe/swimwear/": "2027-01-02",
                "https://camelatoe.com/camel-toe/jeans/": "2027-01-02",
                "https://camelatoe.com/camel-toe/how-to-prevent/": "2027-01-02",
            },
        )

    def test_existing_titles_and_descriptions_stay_put(self) -> None:
        expected = {
            "/": "Camela Toe | Body-Positive Fashion and Creator Content",
            "/camel-toe/": "Camel Toe Guide: Fit, Swimwear and Meaning | Camela Toe",
            "/camel-toe/meaning/": "Camel Toe Meaning: What Does It Mean? | Camela Toe",
            "/camel-toe/leggings/": "Camel Toe Leggings and Yoga Pants Fit | Camela Toe",
            "/camel-toe/swimwear/": "Camel Toe Swimsuit and Bikini Fit Guide | Camela Toe",
            "/camel-toe/jeans/": "Camel Toe Jeans: Rise, Fly Seam, Denim | Camela Toe",
            "/camel-toe/how-to-prevent/": "How to Prevent Camel Toe: Fit, Fabric, Seams | Camela Toe",
        }
        for route, title in expected.items():
            parser = MODULE.PageParser()
            parser.feed(self.pages[route])
            self.assertEqual(parser.title, title)


class LeggingsGuideContractTest(unittest.TestCase):
    """The deepened leggings guide keeps the swimwear page's indexable contract."""

    def setUp(self) -> None:
        self.pages = {
            route: path.read_text(encoding="utf-8")
            for route, path in MODULE.discover_indexable_pages().items()
        }
        self.html = self.pages["/camel-toe/leggings/"]
        self.parser = MODULE.PageParser()
        self.parser.feed(self.html)

    def test_title_description_and_canonical(self) -> None:
        self.assertGreaterEqual(len(self.parser.title), 50)
        self.assertLessEqual(len(self.parser.title), 60)
        self.assertTrue(self.parser.title.endswith("| Camela Toe"))
        self.assertIn("Camel Toe Leggings", self.parser.title)
        self.assertIn("Yoga Pants", self.parser.title)
        description = self.parser.descriptions[0]
        self.assertGreaterEqual(len(description), 140)
        self.assertLessEqual(len(description), 155)
        self.assertTrue(description.lower().startswith("camel toe leggings"))
        self.assertIn("yoga pants", description)
        self.assertIn("squat", description)
        self.assertEqual(
            self.parser.canonicals,
            ["https://camelatoe.com/camel-toe/leggings/"],
        )
        self.assertEqual(
            self.parser.og_urls,
            ["https://camelatoe.com/camel-toe/leggings/"],
        )
        self.assertEqual(self.parser.h1_count, 1)

    def test_schema_matches_the_other_guides(self) -> None:
        documents = MODULE.json_ld_documents(self.html)
        nodes = [node for document in documents for node in MODULE.structured_data_nodes(document)]
        types = [item for node in nodes for item in MODULE.node_types(node)]
        self.assertIn("Article", types)
        self.assertIn("BreadcrumbList", types)
        self.assertIn("FAQPage", types)
        articles = [node for node in nodes if "Article" in MODULE.node_types(node)]
        self.assertEqual(len(articles), 1)
        self.assertEqual(articles[0]["publisher"], MODULE.CAMELA_PERSON)
        self.assertEqual(articles[0]["isPartOf"], {"@id": MODULE.WEBSITE_ID})
        self.assertEqual(articles[0]["datePublished"], "2026-07-23")
        self.assertEqual(articles[0]["dateModified"], "2027-01-02")
        self.assertIn("Updated January 2, 2027", self.html)
        self.assertEqual(MODULE.faq_text_gaps(self.html), [])
        questions = [node.get("name") for node in nodes if "Question" in MODULE.node_types(node)]
        self.assertEqual(
            questions,
            [
                "Why does camel toe show in leggings?",
                "Do seamless-front leggings prevent camel toe?",
                "Which gusset is worth looking for in leggings?",
                "Should I size up in leggings?",
            ],
        )

    def test_internal_links_and_diagram(self) -> None:
        for href in (
            "/camel-toe/",
            "/camel-toe/swimwear/",
            "/camel-toe/meaning/",
            "/#about",
        ):
            self.assertIn(f'href="{href}"', self.html)
        for route in ("/", "/camel-toe/", "/camel-toe/meaning/", "/camel-toe/swimwear/", "/camel-toe/jeans/"):
            self.assertIn('href="/camel-toe/leggings/', self.pages[route])
        self.assertIn('href="/camel-toe/jeans/"', self.html)
        self.assertIn('href="/camel-toe/how-to-prevent/"', self.html)
        self.assertIn("yoga pants", MODULE.visible_text(self.html).lower())
        self.assertIn('id="about"', self.pages["/"])
        diagrams = [
            attrs
            for attrs in self.parser.image_attrs
            if (attrs.get("src") or "").endswith("leggings-construction.svg")
        ]
        self.assertEqual(len(diagrams), 1)
        alt = (diagrams[0].get("alt") or "").lower()
        self.assertIn("center-front seam", alt)
        self.assertIn("gusset", alt)
        self.assertIn("seamless", alt)
        self.assertIn("garments only", alt)
        self.assertEqual(diagrams[0].get("width"), "640")
        self.assertEqual(diagrams[0].get("height"), "820")
        svg = (MODULE.SITE / "assets" / "leggings-construction.svg").read_text(encoding="utf-8")
        self.assertIn('role="img"', svg)
        self.assertIn("aria-labelledby", svg)
        self.assertIn("<title", svg)
        self.assertIn("Center-front seam", svg)
        self.assertIn("Diamond gusset", svg)
        self.assertIn("Seamless front", svg)
        self.assertLess(len(svg.encode("utf-8")), 20_000)
        self.assertIn("https://camelatoe.com/camel-toe/swimwear/", (MODULE.SITE / "sitemap.xml").read_text(encoding="utf-8"))

    def test_page_stays_non_explicit_and_makes_no_ranking_promise(self) -> None:
        visible = MODULE.visible_text(self.html).lower()
        for banned in ("labia", "genital", "vagina", "nude", "will rank", "top 5", "page 1"):
            self.assertNotIn(banned, visible)
        for activity in ("yoga", "running", "gym", "squat", "gsm"):
            self.assertIn(activity, visible)


class JeansGuideContractTest(unittest.TestCase):
    """The jeans guide follows the same indexable-page contract as the other garment pages."""

    def setUp(self) -> None:
        self.pages = {
            route: path.read_text(encoding="utf-8")
            for route, path in MODULE.discover_indexable_pages().items()
        }
        self.html = self.pages["/camel-toe/jeans/"]
        self.parser = MODULE.PageParser()
        self.parser.feed(self.html)

    def test_route_is_required_and_indexable(self) -> None:
        self.assertIn("/camel-toe/jeans/", MODULE.REQUIRED_ROUTES)
        self.assertIn("/camel-toe/jeans/", self.pages)

    def test_title_description_and_canonical(self) -> None:
        self.assertGreaterEqual(len(self.parser.title), 50)
        self.assertLessEqual(len(self.parser.title), 60)
        self.assertTrue(self.parser.title.endswith("| Camela Toe"))
        self.assertIn("Jeans", self.parser.title)
        self.assertIn("Rise", self.parser.title)
        self.assertIn("Fly Seam", self.parser.title)
        self.assertIn("Denim", self.parser.title)
        description = self.parser.descriptions[0]
        self.assertGreaterEqual(len(description), 140)
        self.assertLessEqual(len(description), 155)
        self.assertTrue(description.lower().startswith("camel toe in jeans"))
        self.assertIn("denim", description)
        self.assertIn("shorts", description)
        self.assertEqual(
            self.parser.canonicals,
            ["https://camelatoe.com/camel-toe/jeans/"],
        )
        self.assertEqual(
            self.parser.og_urls,
            ["https://camelatoe.com/camel-toe/jeans/"],
        )
        self.assertEqual(self.parser.h1_count, 1)
        self.assertEqual(
            self.parser.og_images,
            ["https://camelatoe.com/assets/camela-social-card.png"],
        )
        self.assertEqual(self.parser.og_image_widths, ["1200"])
        self.assertEqual(self.parser.og_image_heights, ["630"])

    def test_schema_matches_the_other_guides(self) -> None:
        documents = MODULE.json_ld_documents(self.html)
        nodes = [node for document in documents for node in MODULE.structured_data_nodes(document)]
        types = [item for node in nodes for item in MODULE.node_types(node)]
        self.assertIn("Article", types)
        self.assertIn("BreadcrumbList", types)
        self.assertIn("FAQPage", types)
        articles = [node for node in nodes if "Article" in MODULE.node_types(node)]
        self.assertEqual(len(articles), 1)
        self.assertEqual(articles[0]["publisher"], MODULE.CAMELA_PERSON)
        self.assertEqual(articles[0]["publisher"]["sameAs"], MODULE.OFFICIAL_SAME_AS)
        self.assertEqual(articles[0]["isPartOf"], {"@id": MODULE.WEBSITE_ID})
        self.assertEqual(articles[0]["author"]["name"], "Camela Toe Editorial")
        self.assertEqual(articles[0]["datePublished"], "2026-12-19")
        self.assertEqual(articles[0]["dateModified"], "2027-01-02")
        self.assertIn("Updated January 2, 2027", self.html)
        self.assertEqual(MODULE.faq_text_gaps(self.html), [])
        questions = [node.get("name") for node in nodes if "Question" in MODULE.node_types(node)]
        self.assertEqual(
            questions,
            [
                "Why can jeans show camel toe?",
                "Do high-waisted jeans prevent camel toe?",
                "Should I size up in jeans?",
                "Can a tailor fix jeans I already own?",
                "Are denim shorts different from jeans?",
            ],
        )

    def test_internal_links_and_diagram(self) -> None:
        for href in (
            "/camel-toe/",
            "/camel-toe/leggings/",
            "/camel-toe/swimwear/",
            "/camel-toe/meaning/",
            "/#about",
        ):
            self.assertIn(f'href="{href}"', self.html)
        for route in (
            "/",
            "/camel-toe/",
            "/camel-toe/meaning/",
            "/camel-toe/leggings/",
            "/camel-toe/swimwear/",
            "/camel-toe/how-to-prevent/",
        ):
            self.assertIn('href="/camel-toe/jeans/"', self.pages[route])
        self.assertIn('href="/camel-toe/how-to-prevent/"', self.html)
        self.assertIn("denim", MODULE.visible_text(self.html).lower())
        diagrams = [
            attrs
            for attrs in self.parser.image_attrs
            if (attrs.get("src") or "").endswith("jeans-construction.svg")
        ]
        self.assertEqual(len(diagrams), 1)
        alt = (diagrams[0].get("alt") or "").lower()
        self.assertIn("short front rise", alt)
        self.assertIn("balanced front rise", alt)
        self.assertIn("j-stitch", alt)
        self.assertIn("felled", alt)
        self.assertIn("garments only", alt)
        self.assertEqual(diagrams[0].get("width"), "640")
        self.assertEqual(diagrams[0].get("height"), "900")
        self.assertTrue(diagrams[0].get("aria-describedby"))
        svg = (MODULE.SITE / "assets" / "jeans-construction.svg").read_text(encoding="utf-8")
        self.assertIn('role="img"', svg)
        self.assertIn("aria-labelledby", svg)
        self.assertIn("<title", svg)
        self.assertIn("Short front rise", svg)
        self.assertIn("Balanced front rise", svg)
        self.assertIn("J-stitch fly seam", svg)
        self.assertIn("Felled crotch intersection", svg)
        self.assertLess(len(svg.encode("utf-8")), 20_000)
        sitemap = (MODULE.SITE / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("https://camelatoe.com/camel-toe/jeans/", sitemap)

    def test_page_stays_non_explicit_and_makes_no_ranking_promise(self) -> None:
        visible = MODULE.visible_text(self.html).lower()
        for banned in ("labia", "genital", "vagina", "nude", "will rank", "top 5", "page 1"):
            self.assertNotIn(banned, visible)
        for topic in ("rigid", "stretch", "j-stitch", "gusset", "shorts", "trousers", "sit"):
            self.assertIn(topic, visible)

    def test_hub_points_to_the_jeans_guide(self) -> None:
        hub = self.pages["/camel-toe/"]
        self.assertIn('href="/camel-toe/jeans/"', hub)
        self.assertIn("Updated January 2, 2027", hub)
        self.assertIn('href="/camel-toe/how-to-prevent/"', hub)
        self.assertIn('href="/camel-toe/leggings/"', hub)
        self.assertIn('href="/camel-toe/swimwear/"', hub)
        self.assertIn('href="/camel-toe/jeans/"', hub)
        documents = MODULE.json_ld_documents(hub)
        articles = [
            node
            for document in documents
            for node in MODULE.structured_data_nodes(document)
            if "Article" in MODULE.node_types(node)
        ]
        self.assertEqual(articles[0]["dateModified"], "2027-01-02")


class HowToPreventGuideContractTest(unittest.TestCase):
    """The how-to-prevent guide follows the same indexable-page contract as the other garment pages."""

    def setUp(self) -> None:
        self.pages = {
            route: path.read_text(encoding="utf-8")
            for route, path in MODULE.discover_indexable_pages().items()
        }
        self.html = self.pages["/camel-toe/how-to-prevent/"]
        self.parser = MODULE.PageParser()
        self.parser.feed(self.html)

    def test_route_is_required_and_indexable(self) -> None:
        self.assertIn("/camel-toe/how-to-prevent/", MODULE.REQUIRED_ROUTES)
        self.assertIn("/camel-toe/how-to-prevent/", self.pages)

    def test_title_description_and_canonical(self) -> None:
        self.assertLessEqual(len(self.parser.title), 60)
        self.assertTrue(self.parser.title.endswith("| Camela Toe"))
        self.assertIn("How to Prevent Camel Toe", self.parser.title)
        description = self.parser.descriptions[0]
        self.assertGreaterEqual(len(description), 140)
        self.assertLessEqual(len(description), 155)
        self.assertTrue(description.lower().startswith("how to prevent camel toe"))
        self.assertIn("gussets", description)
        self.assertIn("rise", description)
        self.assertIn("fabric weight", description)
        self.assertIn("liners", description)
        self.assertIn("dressing-room", description)
        self.assertEqual(
            self.parser.canonicals,
            ["https://camelatoe.com/camel-toe/how-to-prevent/"],
        )
        self.assertEqual(
            self.parser.og_urls,
            ["https://camelatoe.com/camel-toe/how-to-prevent/"],
        )
        self.assertEqual(self.parser.h1_count, 1)
        self.assertEqual(
            self.parser.og_images,
            ["https://camelatoe.com/assets/camela-social-card.png"],
        )
        self.assertEqual(self.parser.og_image_widths, ["1200"])
        self.assertEqual(self.parser.og_image_heights, ["630"])
        self.assertEqual(self.parser.twitter_image_widths, ["1200"])
        self.assertEqual(self.parser.twitter_image_heights, ["630"])

    def test_schema_matches_the_other_guides(self) -> None:
        documents = MODULE.json_ld_documents(self.html)
        nodes = [node for document in documents for node in MODULE.structured_data_nodes(document)]
        types = [item for node in nodes for item in MODULE.node_types(node)]
        self.assertIn("Article", types)
        self.assertIn("BreadcrumbList", types)
        self.assertIn("FAQPage", types)
        articles = [node for node in nodes if "Article" in MODULE.node_types(node)]
        self.assertEqual(len(articles), 1)
        self.assertEqual(articles[0]["publisher"], MODULE.CAMELA_PERSON)
        self.assertEqual(articles[0]["publisher"]["sameAs"], MODULE.OFFICIAL_SAME_AS)
        self.assertEqual(articles[0]["isPartOf"], {"@id": MODULE.WEBSITE_ID})
        self.assertEqual(articles[0]["author"]["name"], "Camela Toe Editorial")
        self.assertEqual(articles[0]["datePublished"], "2026-12-26")
        self.assertEqual(articles[0]["dateModified"], "2027-01-02")
        self.assertIn("Updated January 2, 2027", self.html)
        self.assertEqual(MODULE.faq_text_gaps(self.html), [])
        questions = [node.get("name") for node in nodes if "Question" in MODULE.node_types(node)]
        self.assertEqual(
            questions,
            [
                "Can clothing choices prevent camel toe?",
                "Does a gusset prevent camel toe?",
                "Do underwear or liners help?",
                "Should I size up to prevent camel toe?",
                "What should I check in the dressing room?",
            ],
        )

    def test_internal_links_and_diagram(self) -> None:
        for href in (
            "/camel-toe/",
            "/camel-toe/leggings/",
            "/camel-toe/jeans/",
            "/camel-toe/swimwear/",
            "/camel-toe/meaning/",
            "/#about",
        ):
            self.assertIn(f'href="{href}"', self.html)
        for route in (
            "/",
            "/camel-toe/",
            "/camel-toe/meaning/",
            "/camel-toe/leggings/",
            "/camel-toe/swimwear/",
            "/camel-toe/jeans/",
        ):
            self.assertIn('href="/camel-toe/how-to-prevent/"', self.pages[route])
        diagrams = [
            attrs
            for attrs in self.parser.image_attrs
            if (attrs.get("src") or "").endswith("prevent-fit-checklist.svg")
        ]
        self.assertEqual(len(diagrams), 1)
        alt = (diagrams[0].get("alt") or "").lower()
        self.assertIn("center seam", alt)
        self.assertIn("gusset", alt)
        self.assertIn("rise allowance", alt)
        self.assertIn("matte knit", alt)
        self.assertIn("garments only", alt)
        self.assertEqual(diagrams[0].get("width"), "640")
        self.assertEqual(diagrams[0].get("height"), "1000")
        self.assertTrue(diagrams[0].get("aria-describedby"))
        svg = (MODULE.SITE / "assets" / "prevent-fit-checklist.svg").read_text(encoding="utf-8")
        self.assertIn('role="img"', svg)
        self.assertIn("aria-labelledby", svg)
        self.assertIn("<title", svg)
        self.assertIn("Center seam", svg)
        self.assertIn("Gusset panel", svg)
        self.assertIn("Rise allowance", svg)
        self.assertIn("Thicker matte knit", svg)
        self.assertLess(len(svg.encode("utf-8")), 20_000)
        sitemap = (MODULE.SITE / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("https://camelatoe.com/camel-toe/how-to-prevent/", sitemap)

    def test_page_stays_non_explicit_and_makes_no_ranking_promise(self) -> None:
        visible = MODULE.visible_text(self.html).lower()
        for banned in ("labia", "genital", "vagina", "nude", "will rank", "top 5", "page 1"):
            self.assertNotIn(banned, visible)
        for topic in ("gusset", "rise", "fabric", "underwear", "liner", "squat", "dressing"):
            self.assertIn(topic, visible)

    def test_author_box_stays_on_the_homepage_profile(self) -> None:
        self.assertIn('class="author-box" href="/#about"', self.html)
        self.assertIn("fashion, fitness, and official links", self.html)
        self.assertNotIn('href="https://www.instagram.com/', self.html)
        self.assertNotIn('href="https://t.me/', self.html)
        for route in (
            "/camel-toe/",
            "/camel-toe/meaning/",
            "/camel-toe/leggings/",
            "/camel-toe/swimwear/",
            "/camel-toe/jeans/",
        ):
            html = self.pages[route]
            self.assertIn('class="author-box" href="/#about"', html)
            self.assertIn("fashion, fitness, and official links", html)
            self.assertNotIn('href="https://www.instagram.com/', html)
            self.assertNotIn('href="https://t.me/', html)

    def test_homepage_keeps_official_links_and_adds_camelatoe(self) -> None:
        homepage = self.pages["/"]
        visible = MODULE.visible_text(homepage)
        self.assertIn("CamelaToe", visible)
        self.assertIn("camelatoe", visible)
        self.assertRegex(visible, r"(?<![\w./])camelatoe(?!\.com)")
        for snippet in MODULE.OFFICIAL_LINKS_SNIPPETS:
            self.assertIn(snippet, visible)
        self.assertEqual(homepage.count('href="https://www.facebook.com/558918060640371"'), 1)
        self.assertIn('href="https://www.facebook.com/558918060640371"', homepage)
        self.assertEqual(
            MODULE.CAMELA_PERSON["alternateName"],
            ["Camela Toe", "CamelaToe", "camelatoe"],
        )
        self.assertEqual(
            MODULE.WEBSITE_ALTERNATE_NAMES,
            ["Camela Toe", "Camela Toe Official", "CamelaToe", "camelatoe"],
        )
        self.assertIn('href="https://www.instagram.com/cemelatoe/"', homepage)
        self.assertIn('href="https://www.fanvue.com/camela_toe"', homepage)
        self.assertIn('href="https://t.me/camela_toe"', homepage)


class StructuredDataDateTimeTest(unittest.TestCase):
    def test_accepts_iso8601_datetime_with_offset(self) -> None:
        self.assertTrue(
            MODULE.is_iso8601_datetime_with_timezone("2026-07-23T09:20:56+02:00")
        )
        self.assertTrue(MODULE.is_iso8601_datetime_with_timezone("2026-07-23T07:20:56Z"))

    def test_rejects_date_only_or_timezone_free_values(self) -> None:
        self.assertFalse(MODULE.is_iso8601_datetime_with_timezone("2026-07-23"))
        self.assertFalse(
            MODULE.is_iso8601_datetime_with_timezone("2026-07-23T09:20:56")
        )


if __name__ == "__main__":
    unittest.main()
