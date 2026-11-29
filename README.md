# Aura — AI-Powered Shopping Assistant

Aura is an AI-powered shopping assistant designed to make product discovery smarter, easier, and more interactive. Built using Python, Streamlit, LangChain, and Groq, Aura allows users to search for products through natural language, discover products using images, compare ratings, apply filters, and manage shopping orders through a conversational interface.

## Features

- **Natural Language Product Search:** Find products by describing what you are looking for in everyday language.
- **Image-Based Product Search:** Upload a product image and let the vision model identify the product category and generate relevant search keywords.
- **Smart Product Filtering:** Filter products based on price and organic or non-organic preferences.
- **Product Rating Insights:** Retrieve average product ratings and review counts from the database.
- **Minimum Rating Preferences:** Request products that meet a preferred minimum rating.
- **Conversational Shopping:** Interact with the shopping assistant through a chat-based interface.
- **Session Management:** View conversation activity and clear the current shopping conversation.
- **Order Management:** Confirm a product order and save the order record in the local SQLite database.

## Application Preview

### 1. Home Interface

The Aura dashboard provides a clean shopping interface with suggested prompts, shopping features, and image upload functionality.

![Aura Home Interface](screenshots/01-home-interface.png)

### 2. Conversational Product Search

Search for products using natural language. Aura understands product requirements and retrieves relevant options.

![Chat Interaction](screenshots/02-chat-interaction.png)

### 3. AI Agent Processing

The assistant processes user requests and works through the available tools to find relevant products.

![Agent Thinking](screenshots/03-agent-thinking.png)

### 4. Shopping Recommendations

Aura presents product recommendations with product IDs, prices, ratings, and organic status.

![Shopping Results](screenshots/04-shopping-results.png)

### 5. Session Management

The sidebar displays conversation activity and provides an option to clear the current conversation.

![Session Management](screenshots/05-session-management.png)

### 6. Clear Conversation

Users can reset their current conversation and start a fresh shopping session.

![Session Cleared](screenshots/06-session-cleared.png)

### 7. Image-Based Product Search

Upload a product image to identify the product type and discover relevant products from the database.

![Image-Based Product Search](screenshots/07-image-upload.png)

## How It Works

Aura combines conversational AI, image understanding, and database-driven product retrieval.

### Text-Based Product Search

1. The user enters a product request in the Streamlit chat interface.
2. The LangChain-powered agent interprets the request.
3. The agent uses the product search tool to query the SQLite database.
4. Products are filtered according to available criteria such as price and organic status.
5. Product ratings and review counts are retrieved.
6. The assistant presents relevant recommendations in the conversation.

### Image-Based Product Search

1. The user uploads a product image.
2. The vision model analyzes the uploaded image.
3. The model extracts information such as product type, search keywords, organic preference, and description.
4. The extracted keywords are used to search the product database.
5. Relevant product recommendations are displayed in the chat interface.

**Note:** Image-based search uses AI-generated product descriptions and keyword-based database search. It does not perform embedding-based or pixel-level visual similarity matching.

### Order Management

1. The user selects a recommended product.
2. The assistant asks for confirmation before proceeding.
3. After confirmation, the checkout tool records the order in the SQLite database.

The current implementation stores order records locally. It does not integrate with a real payment gateway or shipping service.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| LangChain | AI agent orchestration and tool integration |
| Groq | Large language model inference |
| SQLite | Product, review, and order database |
| SQL | Database queries and product filtering |
| python-dotenv | Environment variable management |

## AI Models

Aura uses two Groq-hosted models for different tasks.

| Model | Purpose |
|---|---|
| `openai/gpt-oss-120b` | Main conversational shopping agent |
| `qwen/qwen3.8-27b` | Vision model for product image analysis |

## Project Structure

```text
Aura-AI-Shopping-Assistant/
│
├── app.py                  # Streamlit application interface
├── shopping_agent.py       # AI agent, tools, and product search logic
├── reviews_api.py           # Product rating and review retrieval
├── setup_db.py              # Database creation and sample data
├── store.db                 # SQLite database
│
├── resources/
│   ├── elephant.png
│   ├── honey.png
│   └── oats.png
│
├── screenshots/
│   ├── 01-home-interface.png
│   ├── 02-chat-interaction.png
│   ├── 03-agent-thinking.png
│   ├── 04-shopping-results.png
│   ├── 05-session-management.png
│   ├── 06-session-cleared.png
│   └── 07-image-upload.png
│
├── .env.sample              # Environment variable template
├── .gitignore
├── .python-version
├── pyproject.toml
└── README.md
```

## Database Design

Aura uses SQLite to store product information, customer reviews, and order records.

The database contains three main tables:

### Products

Stores product information, including:

- Product ID
- Product name
- Description
- Category
- Price
- Organic status

### Reviews

Stores product review information used to calculate:

- Average product rating
- Total number of reviews

### Orders

Stores order records created through the checkout functionality.

The project includes sample product and review data to demonstrate the shopping assistant's capabilities.

## Installation and Setup

Follow these steps to run Aura locally.

### 1. Clone the Repository

```bash
git clone https://github.com/shruti18sk/Aura-AI-Shopping-Assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd Aura-AI-Shopping-Assistant
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**

```bash
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -e .
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

A `.env.sample` file is included as a reference for the environment variable configuration.

Never commit your actual API keys or `.env` file to GitHub.

### 6. Initialize the Database

```bash
python setup_db.py
```

This creates the SQLite database and populates it with sample products and reviews.

### 7. Run the Application

```bash
streamlit run app.py
```

Aura will be available in your browser through the local Streamlit server.

## Example Queries

Try these prompts to explore Aura's shopping capabilities:

**Product Discovery**
- Find organic honey under $15.
- Show me some healthy snacks.
- Find products in the grains and cereals category.

**Price and Preference Filtering**
- Find organic products under $10.
- Show me non-organic snacks.
- Find products with a rating above 4 stars.

**Product Information**
- What are the ratings of these products?
- Which product has the highest rating?
- Show me the available product options.

**Image-Based Search**
- Upload an image of a product to discover related items.

## Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | Required for accessing Groq-hosted AI models |
| `GOOGLE_API_KEY` | Included in the sample environment template |
| `LANGSMITH_API_KEY` | Included in the sample environment template |

The provided application code uses Groq for its language and vision models. The additional variables are included in the environment template but are not required by the described Groq-based workflow.

## Future Improvements

Potential enhancements for Aura include:

- Semantic product search using vector embeddings.
- More advanced visual product matching.
- Persistent user accounts and shopping history.
- Product comparison functionality.
- Integration with real payment gateways.
- Order tracking and delivery management.
- Improved product recommendation algorithms.

## Author

**Shruti**

GitHub: [@shruti18sk](https://github.com/shruti18sk)

---

If you find this project interesting, feel free to explore the repository and its implementation.
