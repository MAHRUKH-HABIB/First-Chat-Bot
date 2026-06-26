 Discord AI Chatbot 🤖

An AI-powered Discord chatbot built using Python, Discord.py, and Groq's Llama 3.3 70B model. The bot remembers recent conversations for each user and stores chat history in a local JSON file, allowing conversations to continue even after restarting the bot.

The project was initially developed using Replit Agent and later migrated to VS Code for local development and better project management.

**Project Features**

- Ask AI questions using `!ai <your question>`
- Remembers the last 10 messages for each user
- Stores conversation history in `chat_history.json`
- Separate memory for every user and channel
- `!forget` command to clear personal chat history
- `!hello` greeting command
- `!about` command to display bot information

**Technologies Used**

- Python 3.10+
- Discord.py
- Groq API
- Llama 3.3 70B Versatile
- python-dotenv
- JSON

**Project Setup**

**Step 1: Clone the Repository**

```bash
git clone https://github.com/MAHRUKH-HABIB/First-Chat-Bot.git

**Step 2: Create a Virtual Environment**

```bash
python -m venv venv

Activate the virtual environment.

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

**Step 3: Install Dependencies**

```bash
pip install -r requirements.txt
```

Required packages:

* discord.py
* groq
* python-dotenv

**Step 4: Create a `.env` File**

Add the following variables:

```env
DISCORD_TOKEN=your_discord_bot_token
GROQ_API_KEY=your_groq_api_key
```

Also enable **Message Content Intent** from your Discord Developer Portal before running the bot.

**Step 5: Run the Bot**

```bash
python main.py
```

Invite the bot to your Discord server using the OAuth2 URL generated from the Discord Developer Portal.

**Available Commands**

| Command          | Description                     |
| ---------------- | ------------------------------- |
| `!ai <question>` | Ask the AI a question           |
| `!forget`        | Clear your saved conversation   |
| `!hello`         | Displays a greeting             |
| `!about`         | Shows information about the bot |


**Project Structure**

```text
BOT/
│── main.py
│── .env
│── chat_history.json
│── requirements.txt
│── .gitignore
└── README.md


**Important Notes**

* The `.env` file is excluded using `.gitignore` to keep API keys secure.
* `chat_history.json` is also ignored because it stores user conversations.
* The bot uses `collections.defaultdict` for in-memory chat history and automatically saves it to a JSON file.
* AI responses are generated using the `llama-3.3-70b-versatile` model through the Groq API.


---

Built for academic assessment using Python, Discord.py, and Groq API.

```
```
