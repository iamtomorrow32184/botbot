saibot - a modern python discord bot
a fully functional, modern discord bot built with python and the powerful discord.py framework (using commands.bot). saibot is designed to be highly responsive, featuring external api integration, robust command handling, and custom keyword responses.

this project demonstrates proficiency in asynchronous programming, external api integration, and professional bot development architecture.

features
1. external api integration

!joke: fetches a random dad joke from the icanhazdadjoke.com api, showcasing external api request handling using the requests library.

2. custom and utility commands

saibot uses the ! prefix for all commands. use !help in discord to see a full list.

command

description

example

!hello

a friendly greeting from saibot.

!hello

!ping

checks the bot's current latency (speed).

!ping

!roll [num]

rolls a random number up to 100 (or specified max).

!roll 500

!flip

flips a coin (heads or tails).

!flip

!8ball [question]

asks the magic 8ball a question.

!8ball will i climb today?

!serverinfo

returns detailed information about the current discord server.

!serverinfo

!userinfo

returns information about you or a tagged member.

!userinfo @sai

!saibot [q]

playful, context-aware advice.

!saibot what should i eat

3. custom keyword responses

climbing: the bot automatically responds to any message containing the word "climbing" (case-insensitive) with a fun, climbing-themed phrase.

saibot advice: the bot provides custom, sometimes aggressive, responses when the question includes keywords like kill or eliminate.

technical stack
language: python 3.13+

framework: discord.py (using commands.bot)

libraries: requests (for external api calls), random

architecture: uses async/await for efficient, non-blocking operations.

development environment: developed on macos, requiring specific configuration for ssl certificates to ensure secure api communication.

setup and installation
to run saibot locally, follow these steps:

prerequisites

install python 3.13+

create a discord bot application and get your bot token.

enable the message content intent in the discord developer portal.

cloning the repository

git clone [your-repository-url]
cd sai-bot

dependencies

install the necessary python libraries:

/path/to/your/python3 -m pip install discord requests

(note: replace /path/to/your/python3 with the correct path found during troubleshooting, e.g., /library/frameworks/python.framework/versions/3.13/bin/python3)

running the bot

secure your token: for production use, you must not commit your token directly. use a tool like environment variables. for local testing, replace the token at the bottom of bot.py.

run the script from your terminal:

/path/to/your/python3 bot.py

contributions
contributions, bug reports, and feature suggestions are welcome!
