# Product Recommendation AI

A smart product recommendation system that uses AI to help users discover products based on their queries, preferences, and reviews.

## Features

- **Product Search**: Search products by keyword, with optional filters for price and organic status
- **Review Analysis**: Get average ratings and review counts for products
- **AI-Powered Recommendations**: Uses LangChain agents with Groq LLM for intelligent product recommendations

## Project Structure

```
product-recommendation-ai/
├── api/
│   ├── ShoppingAgent.py   # AI agent for product search and recommendations
│   └── ReviewsApi.py      # API for product rating/review data
├── store.db               # SQLite database with products and reviews
├── main.py                # Entry point
├── pyproject.toml         # Project dependencies
└── README.md              # This file
```

## Setup

1. Create a virtual environment:
   ```bash
   uv venv
   ```

2. Activate the virtual environment:
   ```bash
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # macOS/Linux
   ```

3. Install dependencies:
   ```bash
   uv sync
   ```

4. Configure environment variables:
   - Copy `.env.example` to `.env` (if available)
   - Add your `GROQ_API_KEY` to the `.env` file

5. Run the application:
   ```bash
   python main.py
   ```

## Environment Variables

| Variable | Description |
|----------|-------------|
| `GROQ_API_KEY` | API key for Groq LLM services |

## Usage

### Search Products

```python
from api.ShoppingAgent import search_products

# Search by keyword
results = search_products("honey")

# Search with filters
results = search_products("honey", max_price=10.0, is_organic=True)
```

### Get Product Ratings

```python
from api.ReviewsApi import get_product_rating, get_product_ratings

# Single product
rating = get_product_rating(product_id=1)

# Multiple products
ratings = get_product_ratings([1, 3, 5, 7])
```

## Dependencies

- Python 3.12+
- langchain
- langchain-groq
- python-dotenv
- See `pyproject.toml` for full list