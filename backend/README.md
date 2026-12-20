# CavSoft Enquiry API (Django)

A deployable backend companion for the static GitHub Pages frontend.

## Features
- `GET /api/health/` health endpoint
- `POST /api/inquiries/` validated enquiry intake
- Django admin for reviewing and updating inquiry status
- Anonymous API throttling (5 requests/hour per client)
- Configurable CORS, HTTPS and secure production cookie settings
- SQLite for local development; PostgreSQL via `DATABASE_URL` in production

## Local setup
```bash
cd backend
python -m venv .venv
# activate the environment, then:
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Set `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS` and `CORS_ALLOWED_ORIGINS` in the deployment environment. Use PostgreSQL for production. Never commit real secrets or `.env` files. The frontend is not connected to this API yet; configure its API URL and deploy this service before accepting real enquiries.

## Endpoints
- `GET /api/health/`
- `POST /api/inquiries/` JSON body: `{ "name": "Example Person", "email": "person@example.com", "company": "Example Ltd", "service": "Custom software", "message": "I would like to discuss a project." }`

Admin: `/admin/`. Create a superuser after migration.


## Staff API authentication
Management endpoints use JWT bearer tokens. Staff users can obtain a token pair at `POST /api/auth/token/` with username and password; refresh at `POST /api/auth/token/refresh/`. Non-staff accounts are rejected. Send the access token as `Authorization: Bearer <access>`. Configure HTTPS, CORS and CSRF/session settings for the actual deployed origin before connecting the browser admin preview. Never expose tokens in logs or commit credentials.
