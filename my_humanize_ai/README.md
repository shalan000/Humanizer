# My Humanize AI

1. Create `.env` file in `my_humanize_ai/` with:

```
DJANGO_SECRET_KEY=dev-secret-do-not-use-in-prod
GEMINI_API_KEY=your_gemini_api_key_here
```

2. Run server:

```
..\.venv\Scripts\python manage.py migrate
..\.venv\Scripts\python manage.py runserver 127.0.0.1:8020
```

Open http://127.0.0.1:8020/

