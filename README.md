# CavSoft Technologies — Corporate Website

[![Browser tests](https://github.com/cavusogluercument/software_company_project/actions/workflows/browser-tests.yml/badge.svg)](https://github.com/cavusogluercument/software_company_project/actions/workflows/browser-tests.yml)

A polished bilingual corporate website concept for an independent software and engineering brand. Built with semantic HTML, responsive CSS and vanilla JavaScript.

## Live demo
https://cavusogluercument.github.io/software_company_project/

## Corporate experience
- Enterprise-inspired navigation, brand system and responsive hero
- Six capability areas: custom software, AI/data, embedded/IoT, automation, cloud platforms and quality engineering
- Four-stage delivery approach
- Selected engineering case studies linking to source repositories
- Company profile, engineering principles, FAQ and project enquiry interface
- Dedicated service catalogue and privacy information page
- Turkish / English, persistent themes and accessible mobile navigation
- Search metadata, sitemap, favicon and reduced-motion support

## Important transparency
CavSoft is presented as an independent software and engineering brand / portfolio concept. This website does not claim verified company registration, employees, customer references, certifications, office locations or commercial delivery history. The enquiry form is currently a front-end demonstration and does not send or store messages; the backend API is not deployed or connected yet. Confirm all business details before representing the brand as a registered operating company.

## Management workspace preview

A responsive static admin UI is available at `admin.html`, with overview, inquiries, customers, projects, proposals, reports and settings modules. It uses illustrative sample records only and is not connected to the Django backend. Automated Playwright screenshots for every module are published under `docs/screenshots/modules/`.

[Open management workspace preview](https://cavusogluercument.github.io/software_company_project/admin.html)

## Backend foundation\n\nA Django REST API and admin backend is included in `backend/`. It provides validated public enquiry intake, staff-only inquiry listing and status updates, Django admin, configurable CORS, HTTPS security settings and anonymous rate limiting. It is not deployed or connected to the static frontend yet; follow `backend/README.md` to configure and deploy it before accepting real enquiries.\n\n## Run locally
```bash
git clone https://github.com/cavusogluercument/software_company_project.git
cd software_company_project
python -m http.server 8000
```
Open http://localhost:8000.

## Quality
Playwright browser tests run in GitHub Actions for desktop and mobile. Lighthouse measurements from the CI lab are recorded in [docs/lighthouse.json](docs/lighthouse.json). These scores are lab results, not guarantees across all devices and networks.

## Structure
- `index.html` — corporate website content
- `admin.html` — management workspace UI preview
- `services.html` — detailed service catalogue
- `privacy.html` — transparent demo privacy notice
- `css/style.css` — responsive design system
- `js/main.js` — navigation, localization, theme, filters and enquiry draft
- `img/` — visual assets from the existing project archive
- `tests/` — Playwright browser tests
- `.github/workflows/` — CI, documentation and release workflows
