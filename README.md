# Aura — AI-Powered Shopping Assistant

Aura is an AI-powered shopping assistant built with **Streamlit, LangChain, Groq, and SQLite**. It helps users discover products, explore organic alternatives, compare customer ratings, and find similar products using image-based search.

The application combines a conversational AI agent with a product database to make product discovery and shopping interactions easier.

## Features

### 1. Smart Product Discovery

- Search products using natural language queries.
- Find products by name, description, or category.
- Filter products according to a maximum price.
- Explore organic and non-organic options.

### 2. Customer Rating Insights

- Retrieve average product ratings.
- Calculate the number of customer reviews.
- Compare products using their ratings.
- Filter recommendations according to a minimum rating requirement.

### 3. Image-Based Product Search

- Upload product images in JPG, JPEG, PNG, or WEBP format.
- Use an AI vision model to identify product attributes.
- Extract product type, search keywords, organic status, and description.
- Search the product database using the extracted information.
- Discover similar product options.

### 4. Shopping and Order Management

- Receive numbered product recommendations with product IDs.
- Select a product from the recommendations.
- Confirm an order through the conversational interface.
- Store order information in the SQLite database.

**Note:** The current checkout functionality records orders in the local database. It does not integrate a real payment gateway or shipping service.

### 5. Conversational Interface

- Interact with the shopping assistant through a chat interface.
- Ask follow-up questions during a shopping session.
- View conversation history.
- Clear the current conversation when needed.
- Use suggested prompts to get started.

## Application Preview

### 1. Home Interface

The Aura homepage introduces the AI shopping assistant and provides access to its main features, including smart discovery, rating insights, and visual search.

![Aura Home Interface](screenshots/01-home-interface.png)

### 2. Chat Interaction

Users can describe their shopping requirements in natural language and receive product recommendations with prices, ratings, and product IDs.

![Chat Interaction](screenshots/02-chat-interaction.png)

### 3. Agent Processing

The AI agent processes follow-up messages and handles shopping requests through its available tools.

![Agent Processing](screenshots/03-agent-thinking.png)

### 4. Shopping Results

Aura presents matching products with their prices, customer ratings, organic status, and product IDs.

![Shopping Results](screenshots/04-shopping-results.png)

### 5. Session Management

The sidebar displays the number of messages in the current shopping session and provides an option to clear the conversation.

![Session Management](screenshots/05-session-management.png)

### 6. Cleared Conversation

After clearing the conversation, the session message counter resets to zero.

![Cleared Session](screenshots/06-session-cleared.png)

### 7. Image-Based Product Search

Users can upload a product image and discover similar products. The AI vision model identifies product attributes and helps search the product database.

![Image-Based Product Search](screenshots/07-image-upload.png)

## How It Works

Aura uses a conversational AI agent connected to a set of specialized tools.

### Text-Based Product Search

1. The user describes the product they are looking for.
2. The AI agent calls `search_products()` to retrieve matching products.
3. The agent calls `get_rating()` to retrieve product ratings.
4. Matching products are presented with their prices, ratings, organic status, and product IDs.
5. The user can explicitly confirm an order.

### Image-Based Product Search

1. The user uploads a product image.
2. The image is temporarily saved by the Streamlit application.
3. The `describe_product_image()` tool sends the image to a vision model.
4. The vision model extracts relevant product attributes.
5. The agent uses the extracted search keywords with `search_products()`.
6. Matching products and their ratings are presented to the user.

### Order Processing

1. The user selects a recommended product.
2. The agent identifies its product ID from the conversation.
3. After explicit confirmation, the agent calls `checkout()`.
4. The order is inserted into the SQLite `orders` table.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| LangChain | AI agent and tool orchestration |
| Groq | Language model and vision model inference |
| SQLite | Product, review, and order database |
| python-dotenv | Environment variable management |
| SQL | Product search and database operations |

### AI Models

The project uses Groq-hosted models through LangChain:

- **`openai/gpt-oss-120b`** — Main conversational shopping agent.
- **`qwen/qwen3.8-27b`** — Vision model for product image analysis.

## Project Structure

```text
Shopping-Agent/
│
├── app.py                  # Streamlit application and user interface
├── shopping_agent.py       # AI agent, tools, and shopping workflows
├── reviews_api.py           # Product rating and review functions
├── setup_db.py              # Database creation and sample data
│
├── store.db                 # SQLite database
├── pyproject.toml            # Project dependencies and configuration
├── .python-version           # Python version configuration
├── .env.sample               # Environment variable template
├── .gitignore                # Git ignored files
│
├── resources/
│   ├── elephant.png
│   ├── honey.png
│   └── oats.png
│
└── screenshots/
    ├── 01-home-interface.png
    ├── 02-chat-interaction.png
    ├── 03-agent-thinking.png
    ├── 04-shopping-results.png
    ├── 05-session-management.png
    ├── 06-session-cleared.png
    └── 07-image-upload.png
```

## Database Design

Aura uses SQLite to store product information, customer reviews, and order records.

The database contains three main tables:

### 1. Products

Stores product details, including:

- Product ID
- Product name
- Category
- Price
- Description
- Organic status

### 2. Reviews

Stores customer review information, including:

- Review ID
- Product ID
- Rating
- Reviewer name
- Review text

### 3. Orders

Stores order records, including:

- Order ID
- Product ID
- Product name
- Price
- Order timestamp

The database is initialized with **32 sample products** across multiple categories, along with sample customer reviews.

## Installation and Setup

### Prerequisites

- Python 3.14
- pip
- A Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/shruti18sk/Shopping-Agent.git
cd Shopping-Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -e .
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.sample` as a template.

```env
GROQ_API_KEY=your_groq_api_key_here
```

Keep your actual API key private. Never commit your `.env` file to GitHub.

### 5. Initialize the Database

```bash
python setup_db.py
```

This creates the database tables and inserts the sample products and reviews.

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Example Queries

Try these prompts in Aura:

- Find organic honey under $15.
- Show me products with 4.5+ ratings.
- I want healthy snacks under $10.
- Find organic almond milk.
- Find products similar to this image.

## Environment Variables

| Variable | Purpose |
|---|---|
| `GROQ_API_KEY` | Required for the Groq language and vision models |
| `GOOGLE_API_KEY` | Included in the sample environment template |
| `LANGSMITH_API_KEY` | Included in the sample environment template |

The currently shared agent implementation uses Groq directly. Google API and LangSmith credentials are present in the sample template but are not directly used by the shared application code.

## Future Improvements

Potential improvements for future versions include:

- Real payment gateway integration.
- Product inventory management.
- Persistent user accounts and shopping histories.
- More advanced image similarity search.
- Product recommendations based on user preferences.
- Improved database transaction and error handling.
- Order tracking and shipping integration.

## Author

**Shruti**

GitHub: [@shruti18sk](https://github.com/shruti18sk)

---

*Aura — Making product discovery smarter with conversational AI.*
