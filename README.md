# Saibot

![Python Version](https://img.shields.io/badge/python-3.13%2B-blue)

**Saibot** is a robust, asynchronous Discord bot engineered with Python and the `discord.py` framework. It serves as a demonstration of scalable bot architecture, featuring RESTful API integration, event-driven message handling, and real-time latency monitoring.

---

## 🔗 Add to Server
You can invite Saibot to your Discord server to test its functionality directly using the link below:

[**Invite Saibot to Your Server**](https://discord.com/oauth2/authorize?client_id=1428217521831411882&permissions=116736&integration_type=0&scope=bot)

---

## 🛠 Technical Highlights

This project demonstrates proficiency in the following core areas:

* **Asynchronous Programming:** Utilizes Python's `asyncio` library to handle non-blocking operations, ensuring the bot remains responsive even during network requests or heavy processing.
* **REST API Integration:** Implements the `requests` library to consume external endpoints (e.g., `icanhazdadjoke` API), parsing JSON data dynamically.
* **Event-Driven Architecture:** Uses listeners (`@bot.event`) to process message streams in real-time for context-aware responses (e.g., keyword detection).
* **Security Best Practices:** Structured to support environment variable management for sensitive token handling.

---

## ⚡ Features & Commands

Saibot utilizes the standard `!` prefix for command execution.

### Utilities
| Command | Description | Technical Function |
| :--- | :--- | :--- |
| `!ping` | Checks bot latency. | Measures WebSocket heartbeat latency in ms. |
| `!serverinfo` | Server analytics. | Fetches `ctx.guild` metadata (member count, region, ID). |
| `!userinfo [member]` | User analytics. | Introspects `discord.Member` objects for join dates/roles. |
| `!help` | Command directory. | Dynamically generates a list of available cogs/commands. |

### Fun & Logic
| Command | Description | Technical Function |
| :--- | :--- | :--- |
| `!joke` | random Dad Joke. | `GET` request to external JSON API. |
| `!roll [n]` | RNG Roller. | Uses `random` module with boundary validation. |
| `!8ball [q]` | Magic 8-Ball. | Random selection from pre-defined array structures. |

### Event Listeners
* **Keyword Detection:** The bot listens to the message stream for specific substrings (e.g., "climbing") to trigger context-specific engagement without explicit command invocation.

---

## 💻 Local Development Setup

To run this bot locally for development or testing purposes, follow these standard procedures.

### Prerequisites
* Python 3.13+
* A Discord Developer Application (Bot Token)

### 1. Clone the Repository
```bash
git clone [https://github.com/saimongh/botbot.git](https://github.com/saimongh/botbot.git)
cd botbot
