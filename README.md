## OLX Marketplace Backend

Production-ready Django REST backend for a marketplace platform similar to OLX.

### Tech stack

- **Backend**: Django 4.x, Django REST Framework
- **Auth**: SimpleJWT (Telegram-based login)
- **DB**: PostgreSQL
- **Cache/Queue**: Redis, Celery
- **Docs**: drf-spectacular (OpenAPI/Swagger)
- **Other**: django-filter, Pillow, python-dotenv

### Project structure

- `config/` – Django project, settings, Celery app
- `apps/`
  - `authentication/` – Telegram login, JWT refresh/logout
  - `users/` – custom `User`, profile endpoints (`/me`, upgrade to seller)
  - `sellers/` – seller profiles and public views
  - `categories/` – hierarchical categories
  - `products/` – products, images, filters, Celery expiration
  - `favorites/` – favorites with denormalized `favorite_count`
  - `orders/` – orders and status management
  - `reviews/` – reviews and seller rating
  - `common/` – shared mixins, repositories, services, pagination
  - `core/` – enums/constants and base signals hook

### Environment

Copy `.env.example` to `.env` and adjust:

```bash
cp .env.example .env
```

Key variables:

- `SECRET_KEY`, `DEBUG`
- `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`, `POSTGRES_PORT`
- `REDIS_URL`

### Local development (Python + PostgreSQL)

```bash
python -m venv venv
source venv/bin/activate  # Windows PowerShell: venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

Start Celery worker and beat (in separate terminals) once Redis is running:

```bash
celery -A config.celery_app worker -l info
celery -A config.celery_app beat -l info
```

### Key API endpoints (v1)

- **Auth**
  - `POST /api/v1/auth/telegram-login/`
  - `POST /api/v1/auth/refresh/`
  - `POST /api/v1/auth/logout/`
- **Users**
  - `GET /api/v1/users/me/`
  - `PATCH /api/v1/users/me/`
  - `POST /api/v1/users/me/upgrade-to-seller/`
- **Sellers**
  - `GET /api/v1/sellers/{id}/`
  - `GET /api/v1/sellers/{id}/products/`
- **Categories**
  - `GET /api/v1/categories/`
  - `GET /api/v1/categories/{slug}/`
  - `GET /api/v1/categories/{slug}/products/`
- **Products**
  - `GET /api/v1/products/`
  - `GET /api/v1/products/{id}/`
  - `POST /api/v1/products/`
  - `PATCH /api/v1/products/{id}/`
  - `DELETE /api/v1/products/{id}/`
  - `POST /api/v1/products/{id}/publish/`
  - `POST /api/v1/products/{id}/archive/`
  - `POST /api/v1/products/{id}/sold/`
- **Favorites**
  - `GET /api/v1/favorites/`
  - `POST /api/v1/favorites/`
  - `DELETE /api/v1/favorites/{id}/`
- **Orders**
  - `GET /api/v1/orders/`
  - `POST /api/v1/orders/`
  - `GET /api/v1/orders/{id}/`
  - `PATCH /api/v1/orders/{id}/`
- **Reviews**
  - `GET /api/v1/reviews/`
  - `POST /api/v1/reviews/`

### Filtering & search (products)

`GET /api/v1/products/` supports:

- Query params:
  - `category` – category ID
  - `region`
  - `min_price`
  - `max_price`
  - `search` – searches `title`, `description`
  - `ordering` – e.g. `created_at`, `-price`, `view_count`, `favorite_count`

### API docs (Swagger/OpenAPI)

- OpenAPI schema: `GET /api/schema/`
- Swagger UI: `GET /api/docs/`

TG_BOT: @olx_demo_bot