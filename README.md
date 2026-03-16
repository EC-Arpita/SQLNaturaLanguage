<<<<<<< HEAD
## Natural Language to SQL Query Execution Application

### Overview

The Natural Language to SQL Query Execution Application is a cutting-edge Python project that seamlessly blends the power of Natural Language Processing (NLP) with SQL database queries. This interactive application allows users, regardless of their SQL knowledge, to effortlessly execute SQL queries using intuitive and human-readable natural language inputs.

![Getting Started](docs/video/test.gif)

### Why it's Useful

The application is highly valuable as it enables individuals without SQL knowledge to effortlessly query the database using natural language. In this specific use case, consider a scenario where we have customer data, including the probability of purchase. A marketing professional can use plain English to query for customers with the highest likelihood of making a purchase. This intuitive approach empowers marketing teams to make data-driven decisions and target high-probability customer segments effectively. With real-time insights at their fingertips, marketers can focus on converting potential leads with ease and efficiency.

### Technology Stack

The project leverages the following technologies:

- Python: The primary programming language used for developing the application.
- Streamlit: A user-friendly web framework for creating interactive data apps, serving as the user interface.
- OpenAI GPT-3.5 Turbo: The advanced NLP language model used for transforming natural language prompts into SQL queries.
- SQLAlchemy: A powerful SQL toolkit and Object-Relational Mapper (ORM) utilized for database connections.

### Getting Started

To launch the application, follow these steps:

1. Clone the repository to your local machine:
   ```bash
   git clone <repository-url>
   cd SQLNaturaLanguage
   ```

2. Create and activate a virtual environment:
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate

   # Linux/Mac
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install the required dependencies:
   ```bash
   pip install streamlit
   pip install sqlalchemy
   pip install langchain
   pip install langchain-community
   pip install langchain-experimental
   ```

4. Set up your OpenAI API key:
   ```bash
   # Windows PowerShell
   $env:OPENAI_API_KEY = "your-api-key-here"

   # Linux/Mac
   export OPENAI_API_KEY="your-api-key-here"
   ```
   You can get an API key from https://platform.openai.com/api-keys

5. Run the application:
   ```bash
   python -m streamlit run src/streamlit_app.py
   ```

The application will open in your default web browser at http://localhost:8501

### Features

- Intuitive Chat-Like Interface: Users can interact with the application using a user-friendly and engaging chat-like interface, making SQL queries easy and approachable.
- Natural Language Processing: The NLP-powered language model understands natural language prompts and generates SQL queries accordingly.
- Database Interaction: The application connects seamlessly to the specified SQL database, executing queries and returning results in real-time.
- Error Handling: Comprehensive error handling ensures a smooth user experience even in the presence of invalid inputs.

### Usage

1. Once the application is running, you'll see the "Lead Scoring Analyzer" interface
2. Use the slider to select how many results you want to see (1-10)
3. Type your question in natural language in the input box
4. Click "ASK" to execute your query
5. View the results in the table format below your question

### Troubleshooting

If you encounter any issues:

1. Make sure all dependencies are installed correctly
2. Verify that your OpenAI API key is set correctly
3. Check that the SQLite database file exists at `data/marketing.db`
4. If port 8501 is already in use, you can kill the process using:
   ```bash
   # Windows
   taskkill /F /IM python.exe
   
   # Linux/Mac
   pkill -f streamlit
   ```

### Contributions

We welcome contributions to enhance the application's capabilities and usability. To contribute, please follow the guidelines in the `CONTRIBUTING.md` file.

Let's make database interactions a breeze with the power of natural language and SQL integration! Feel free to share your feedback and ideas to improve the application further. Happy querying! 😎🚀

Structure

```
SQLNaturaLanguage
├─ .streamlit
│  └─ config.toml
├─ data
│  └─ marketing.db
├─ docs
│  ├─ images
│  │  └─ init_page.PNG
│  └─ video
│     └─ test.gif
├─ README.md
├─ requirements.txt
├─ src
│  ├─ generative_ai.py
│  ├─ streamlit_app.py
│  ├─ utilities
│  │  ├─ config.py
│  │  ├─ __init__.py
│  │  └─ __pycache__
│  ├─ __init__.py
│  └─ __pycache__
└─ __pycache__
=======
# SQLNaturaLanguage
>>>>>>> 609fffb2a174e5a1f25a791bc9d9ad7cc85a524e
