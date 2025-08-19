
# MLB Prediction Copilot

A Streamlit web app for predicting Major League Baseball (MLB) player stats such as batting average and strikeouts.

## Features

* Chat interface to query player performance in plain English
* Predictions for batting average and strikeouts over a chosen period
* Automatic player name-to-ID lookup
* Simple browser-based interface built with Streamlit

## Quick Start

### Prerequisites

* Python 3.8+
* OpenAI API key
* Kumo API key

### Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd kumo_hack
   ```

3. Install dependencies:

   ```bash
   uv sync
   ```

4. Configure environment variables:

   * Copy `credentials.env.example` → `credentials.env`
   * Add your API keys

### Run the App

```bash
make streamlit
```

Then open `http://localhost:8501` in your browser.

## Project Structure

* `main.py` – Streamlit entry point
* `chatbot.py` – Chat agent and query logic
* `config.py` – App configuration
* `kumo_predict/` – Prediction functions and utilities

## How It Works

* LangChain manages the chatbot logic
* OpenAI handles natural language queries
* Kumo API provides player data and predictions
* Streamlit powers the front-end

## License

MIT License – see [LICENSE](LICENSE).


