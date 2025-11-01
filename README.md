# CSC News Backend

A FastAPI-based backend for a news platform.

## Features

- User authentication (JWT tokens)
- News article management
- Categories and tags
- Comments system
- User profiles
- Role-based access control

## Tech Stack

- Python 3.9+
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic (migrations)
- Pydantic
- JWT Auth

## Getting Started

1. Clone the repository:
```bash
git clone https://github.com/yourusername/csc-news-be.git
cd csc-news-be
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
.\venv\Scripts\activate  # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Run database migrations:
```bash
alembic upgrade head
```

6. Start the development server:
```bash
uvicorn app.main:app --reload
```

## Project Structure

```
fastapi_news/
├── app/
│   ├── api/
│   │   └── v1/          # API routes
│   ├── core/            # Settings, security
│   ├── db/              # Database models
│   ├── schemas/         # Pydantic models
│   ├── services/        # Business logic
│   └── utils/           # Helper functions
├── alembic/             # Database migrations
├── tests/               # Test suite
└── requirements.txt     # Dependencies
```

## API Documentation

Once the server is running, you can access:
- Interactive API docs: http://localhost:8000/docs
- Alternative API docs: http://localhost:8000/redoc

## Testing

Run tests with pytest:
```bash
pytest
```

With coverage:
```bash
pytest --cov=app
```

## Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.