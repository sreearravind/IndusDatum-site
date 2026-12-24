# IndusDatum — standalone website

**Materials Intelligence for Reliable Manufacturing.**

This is the standalone, research-stage venture website for IndusDatum. It is independent of the professional portfolio, FDIP and MDIP repositories. All pages are static and use relative local links, so the site works at a repository-based GitHub Pages path or on a local server.

## Review and publication

The founder approved the first release on 23 December 2026. The review branch has been merged into `main`, and the site is published at [https://sreearravind.github.io/IndusDatum-site/](https://sreearravind.github.io/IndusDatum-site/). Future deployment runs remain manual and require the founder’s approval.

The BHASKAR founder milestone is recorded without the registration identifier. Add the identifier only after the founder explicitly authorizes its public display. The website does not claim legal incorporation, DPIIT recognition, endorsement, paid deployments, or production certification.

## Site map

| File | Purpose |
| --- | --- |
| `index.html` | Homepage: hero, problem, data-to-decision funnel, platforms, applications, research, milestones, founder, contact |
| `platforms.html` | Platform comparison and technical maturity |
| `fdip.html` | FDIP's research workflow, documentation and demo boundary |
| `mdip.html` | MDIP backend prototype, public architecture, MDIP-SR proposal and demo |
| `research.html` | Published and accepted research, data provenance, experimental evidence |
| `applications.html` | Target uses, bounded pilot and industrial validation caveats |
| `about.html` | Mission, ecosystem milestones and founder |
| `contact.html` | Topic-specific mailto actions and contact details; no data collection |

## Project structure

```
src/build.py                 # shared page layouts, components and content
site/
  index.html                 # generated static pages
  platforms.html
  fdip.html
  mdip.html
  research.html
  applications.html
  about.html
  contact.html
  robots.txt / sitemap.xml
  .nojekyll
  assets/
    css/site.css              # brand palette, layouts, responsive styles
    js/site.js                # navigation, scroll-linked 3D funnel, reduced-motion support, copy email
    img/                      # optimised public imagery and original brand assets
tools/check.py               # static navigation/metadata/asset and flow checks
tools/check_flow.js          # optional Node.js scroll-motion logic check
.github/workflows/pages.yml  # manual, confirmation-gated Pages workflow
```

## Local preview

Python 3.11+ is sufficient; no dependencies, build framework, analytics scripts or backend required.

```bash
python src/build.py
python tools/check.py
python -m http.server 8000 --directory site
```

Optional: run `node tools/check_flow.js` to check the funnel’s motion logic. Scroll down from the industrial challenge, or use the hero’s "Follow the data flow" link. The perspective-projected 3D model uses circular frustum geometry and a layered compute core; its static WebP render remains readable without JavaScript and respects reduced-motion preferences; the animation does not intercept or lock scrolling.

Open http://localhost:8000/ . The generated `site/` files are also committed so opening `site/index.html` directly works for offline review. The demos, DOI and public repositories are external links and need internet access. Contact actions open the visitor's email client; the site does not submit or store any form data.

## Deployment and future updates (only after approval)

1. Review any proposed changes and merge their pull request to `main` only after founder approval.
2. **Settings → Pages → Build and deployment** is configured with **GitHub Actions** as the source.
3. Open **Actions → Deploy IndusDatum to GitHub Pages → Run workflow**. Select the `main` branch and confirm founder approval using the required checkbox.
4. The workflow regenerates the static pages, validates local paths and uploads only `site/`. No private material is involved. The workflow has **no push, PR or scheduled deployment trigger**.
5. Confirm the deployment and smoke-test the homepage and all navigation links at https://sreearravind.github.io/IndusDatum-site/ .

Never add proprietary material, credentials, raw private datasets or internal documentation to this repository.

## Content and image provenance

- Public FDIP demo repository: https://github.com/sreearravind/fatigue_DBMS (demonstration, selected placeholders).
- FDIP publication repository: https://github.com/sreearravind/Fatigue-Data-Infrastructure-for-Reliability-Analytics ; DOI https://doi.org/10.1007/s11665-026-14593-5 . The 85 records are experimentally anchored and expanded, not independent fatigue tests.
- MDIP public showcase: https://github.com/sreearravind/MDIP-Research-Showcase . Only public-facing prototype features and roadmap distinctions are described. The controlled-access backend is not distributed or linked.
- Founder photo: founder's existing public professional portfolio, `photo.jpg`, resized and stripped of metadata for web delivery.
- `ecap-micrographs.webp`: crop of the ECAP 90° and 120° labelled panels from the founder's public 2024 3MT poster (https://sreearravind.github.io/sreearravind-site/3MT-poster.html). Cropping excludes unrelated poster text; the microscopy itself is not altered. Recheck that the original imagery is approved for this venture website before public deployment.
- `mdip-architecture.webp`: resized public conceptual diagram from the MDIP Research Showcase. It represents intended architecture, not deployed technology.
- Hero lineage, 3D data-to-decision funnel (original projected geometry and matching WebP fallback), platform schematics, favicon and social graphic: original design elements. The home funnel illustrates the longer-term hybrid intelligence vision and explicitly distinguishes the implemented FDIP and MDIP scope from proposed integration and validation. The hero is explicitly marked conceptual; it does not represent a live dashboard or experimental output.
- Publication acceptance and ecosystem milestones are based on the founder's 23 December 2026 career record; they are labelled as accepted or ecosystem engagement, not independent publication/deployment verification.
- No third-party manufacturing photos or fabricated product screenshots have been added. Review-time enhancements can incorporate permissioned actual manufacturing photographs and UI screenshots once supplied/verified.

## Maintenance

Edit shared content and layouts in `src/build.py`; styles and behaviours are in `site/assets/`. Regenerate and test before committing. Update contact details, evidence status and canonical/social metadata as required. Keep research and industrial claims current and conservative.

