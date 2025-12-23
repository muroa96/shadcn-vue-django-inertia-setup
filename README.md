# Django + Inertia + Vue Project

A modern full-stack web application using Django backend with Vue.js frontend, connected via Inertia.js. Includes shadcn-vue UI components and Tailwind CSS.

## Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Django 6.0 |
| Frontend | Vue 3.5 |
| Bridge | Inertia.js 2.0 |
| Build Tool | Vite 6.0 |
| CSS | Tailwind CSS 4.0 |
| UI Components | shadcn-vue |
| Authentication | django-allauth |

## Prerequisites

- Python 3.12+
- Node.js 18+
- npm or pnpm

## Setup Instructions

### 1. Clone the repository

```bash
mkdir myproject
cd myproject
git clone <repository-url> .
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

# macOS/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install Python dependencies

```bash
pip install -e .
```

### 4. Install Node.js dependencies

```bash
npm install
```

### 5. Create environment file

Create a `.env` file in the `myproject`:

```bash
SECRET_KEY="your-secret-key-here"
```

You can generate a secret key using:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 6. Run database migrations

```bash
python manage.py migrate
```

## Running the Development Server

You need to run **two terminals** simultaneously:

### Terminal 1 - Django Server

```bash
python manage.py runserver
```

### Terminal 2 - Vite Dev Server

```bash
npm run dev
```

## Accessing the Application

Once both servers are running, open your browser:

| Page | URL |
|------|-----|
| Home | http://localhost:8000/ |
| Button Demo | http://localhost:8000/button-demo/ |
| Admin | http://localhost:8000/admin/ |

## Running with Docker (Alternative)

If you prefer using Docker:

```bash
docker-compose up
```

This will start both Django and Vite servers automatically.

**Note:** If you're using Docker exclusively (without running local setup), run migrations on first setup:
```bash
docker-compose run web uv run python manage.py migrate
```

## Project Structure

```
myproject/
├── backend/              # Django project settings and views
│   ├── settings.py
│   ├── urls.py
│   └── views.py
├── frontend/             # Vue.js frontend
│   ├── css/
│   │   └── tailwind.css
│   └── js/
│       ├── components/   # Vue components
│       │   └── ui/       # shadcn-vue components
│       ├── pages/        # Inertia pages
│       ├── lib/
│       │   └── utils.js  # Utility functions
│       └── main.js
├── templates/            # Django templates
├── docs/                 # Documentation
├── docker-compose.yaml
├── vite.config.js
├── tailwind.config.js
├── package.json
└── pyproject.toml
```

## Adding shadcn-vue Components

To add more UI components:

```bash
npx shadcn-vue@latest add <component-name>

# Examples
npx shadcn-vue@latest add button
npx shadcn-vue@latest add card
npx shadcn-vue@latest add input
npx shadcn-vue@latest add dialog
```

For detailed setup instructions, see [docs/shadcn-vue-setup-guide.md](docs/shadcn-vue-setup-guide.md).

## Documentation

- [shadcn-vue Setup Guide](docs/shadcn-vue-setup-guide.md) - How to set up shadcn-vue in this project
