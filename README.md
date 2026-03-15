# Emag Web Scraper

This project is a Python-based web scraper for monitoring product prices on the eMAG website. It uses Playwright to scrape product data, SQLAlchemy to store it in a PostgreSQL database, and sends notifications for price changes via Telegram.

## Features

- Scrapes product information (name, price, URL).
- Stores data in a PostgreSQL database.
- Tracks price history (current, old, highest, lowest).
- Sends Telegram notifications for price drops and increases.
- Containerized with Docker for easy deployment.

## Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL
- A Telegram Bot and Chat ID
- Docker (optional)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/EmagScraper.git
    cd EmagScraper
    ```

2.  **Create a `.env` file:**
    Create a `.env` file in the root directory and add the following environment variables:
    ```
    DB_USER=your_db_user
    DB_PASS=your_db_password
    POSTGRES_HOST=localhost
    DB_NAME=emagdb
    BOT_TOKEN=your_telegram_bot_token
    CHAT_ID=your_telegram_chat_id
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Install Playwright browsers:**
    ```bash
    playwright install --with-deps chromium
    ```

## Usage

### Running with Python

To run the scraper directly, execute the `main.py` script:

```bash
python emag_scraper_project/main.py
```

### Running with Docker

You can also build and run the scraper using Docker:

1.  **Build the Docker image:**
    ```bash
    docker build -t emag-scraper .
    ```

2.  **Run the Docker container:**
    Make sure your PostgreSQL database is accessible from the container. You may need to configure the `POSTGRES_HOST` in your `.env` file accordingly (e.g., use `host.docker.internal` if running Docker on your local machine).
    ```bash
    docker run --env-file .env emag-scraper
    ```

## Project Structure

```
EmagScraper/
├───.env                # Environment variables
├───Dockerfile          # Docker configuration
├───requirements.txt    # Python dependencies
└───emag_scraper_project/
    ├───main.py             # Main entry point of the application
    ├───emag_scraper.py     # Handles the web scraping logic
    ├───database.py         # Manages database connections and operations
    ├───models.py           # Defines the database schema
    ├───notifier.py         # Sends notifications (e.g., via Telegram)
    └───logs/               # Log files
```

## Built With

- [Python](https://www.python.org/)
- [Playwright](https://playwright.dev/python/) - For web scraping
- [SQLAlchemy](https://www.sqlalchemy.org/) - For database interaction
- [PostgreSQL](https://www.postgresql.org/) - Database
- [Docker](https://www.docker.com/) - Containerization
- [Telegram API](https://core.telegram.org/bots/api) - For notifications
