# CavSoft | Software Company Website

[![Browser tests](https://github.com/cavusogluercument/software_company_project/actions/workflows/browser-tests.yml/badge.svg)](https://github.com/cavusogluercument/software_company_project/actions/workflows/browser-tests.yml)

A bilingual, responsive software company website concept and engineering portfolio demonstration. Built with semantic HTML, CSS and vanilla JavaScript.

## Live demo

[Open CavSoft](https://cavusogluercument.github.io/software_company_project/) — hosted on GitHub Pages.

## Features

- Responsive layout and accessible mobile navigation
- English / Turkish language switching
- Persistent light and dark themes
- Filterable portfolio with real GitHub project links
- Technology image gallery using original repository assets
- Validated contact draft form (no backend, no message transmission)
- FAQ, reduced-motion-aware hover effects, favicon and social metadata
- No build step or external runtime dependencies

## Project gallery

These are original illustrative assets, not screenshots of the current interface.

| Development | Design |
| --- | --- |
| ![Development illustration](img/development.jpg) | ![Design illustration](img/design.jpg) |
| **Company concept** | **Original website preview** |
| ![Company illustration](img/company.jpg) | ![Original website screenshot](software_company.png) |

The original website preview represents the legacy design, not the current release.

## Run locally

```bash
git clone https://github.com/cavusogluercument/software_company_project.git
cd software_company_project
python -m http.server 8000
```

Open http://localhost:8000.

## Structure

```text
index.html       Page content
css/style.css    Responsive design and themes
js/main.js       Navigation, filters, localization and draft form
img/             Original visual assets
README.md        Documentation
```

## Roadmap

- [x] Responsive redesign
- [x] Theme and project filtering
- [x] Bilingual interface
- [x] Image gallery and contact draft
- [x] Basic SEO metadata and FAQ
- [x] Current-version browser screenshots generated in CI
- [x] Automated browser tests and CI (14 passed)
- [x] GitHub Pages deployment verified
- [ ] Optional contact backend

This is a portfolio demonstration, not a claim of an operating company. Browser tests passed; original image licensing review remains pending.

## Browser testing

Install Node.js and Python, then run:

```bash
npm install
npx playwright install chromium
npm test
```

Desktop and mobile tests cover navigation, images, theme, localization, filtering and contact drafts. GitHub Actions uploads reports and screenshots as artifacts; the badge reflects actual workflow status. Current screenshots are embedded below and stored permanently in `docs/screenshots/`.

CI uses Ubuntu 24.04 explicitly to avoid unsupported runner upgrades. The first run failed during Chromium installation on Ubuntu 26.04; the updated runner and Playwright version passed all 14 tests.

## Verified baseline

- 14/14 browser tests passed (7.6 seconds).
- npm audit: 0 reported vulnerabilities.
- GitHub Pages deployment succeeded.
- [Verified run](https://github.com/cavusogluercument/software_company_project/actions/runs/50502340085) · [Screenshot and report artifact](https://github.com/cavusogluercument/software_company_project/actions/runs/50502340085/artifacts/17314584536) (expires January 2, 2027).

## Current interface screenshots

<!-- screenshots:start -->
| Desktop | Mobile |
| --- | --- |
| ![Desktop light](docs/screenshots/desktop-light.png) | ![Mobile light](docs/screenshots/mobile-light.png) |
| ![Desktop dark](docs/screenshots/desktop-alternate-theme.png) | ![Mobile dark](docs/screenshots/mobile-alternate-theme.png) |

Lighthouse (CI lab measurement): performance: 100 | accessibility: 100 | best-practices: 100 | seo: 100
<!-- screenshots:end -->

[Full Lighthouse JSON report](docs/lighthouse.json) · [Successful documentation workflow](https://github.com/cavusogluercument/software_company_project/actions/runs/50502483242). Scores are lab measurements, not guarantees for every device or network.
