import discord
from discord.ext import commands
import random
import requests

# new responses for the climbing keyword (global list)
climbing_responses = [
    "DID SOMEONE SAY CLIMBING?",
    "I LOVE CLIMBING!",
    "chalk so yummy",
    "saibot requires chalk!",
    "SEND IT !! 🧗"
]


# bot setup with intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to discord!')
    print(f'bot is in {len(bot.guilds)} servers')

@bot.event
async def on_message(message):
    # don't respond to ourselves
    if message.author == bot.user:
        return
    
    # new: check for the "climbing" keyword (case-insensitive)
    if "climbing" in message.content.lower():
        await message.channel.send(random.choice(climbing_responses))
        # we do not use 'return' here, allowing the message to still be
        # processed as a command if, for example, the user types "!ping climbing"
    
    # process commands
    await bot.process_commands(message)

# basic commands
@bot.command(name='hello', help='says hello to you!')
async def hello(ctx):
    greetings = [
        f'hello {ctx.author.mention}! i am saibot 🤖',
        f'hey there {ctx.author.mention}! your favorite clanka reporting for duty!',
        f'yo {ctx.author.mention}! what\'s good?',
        f'greetings {ctx.author.mention}! saibot at your service!',
        f'what\'s up {ctx.author.mention}? 👋',
        f'howdy {ctx.author.mention}! nice to see you!',
        f'*beep boop* hello {ctx.author.mention}! 🤖'
    ]
    await ctx.send(random.choice(greetings))

@bot.command(name='ping', help='check bot latency')
async def ping(ctx):
    latency = round(bot.latency * 1000)
    await ctx.send(f'pong! 🏓 latency: {latency}ms')

@bot.command(name='roll', help='roll a number (e.g., !roll 100 rolls 1-100, max 1000)')
async def roll(ctx, max_num: int = 100):
    if max_num < 1:
        await ctx.send('please enter a number greater than 0!')
        return
    if max_num > 1000:
        await ctx.send('maximum roll is 1000! try a smaller number.')
        return
    result = random.randint(1, max_num)
    await ctx.send(f'🎲 you rolled a **{result}** (1-{max_num})')

@bot.command(name='flip', help='flip a coin')
async def flip(ctx):
    result = random.choice(['heads', 'tails'])
    await ctx.send(f'🪙 {result}!')

@bot.command(name='serverinfo', help='get server information')
async def serverinfo(ctx):
    guild = ctx.guild
    embed = discord.Embed(title=f'{guild.name}', color=discord.Color.blue())
    embed.add_field(name='server id', value=guild.id)
    embed.add_field(name='members', value=guild.member_count)
    embed.add_field(name='created', value=guild.created_at.strftime('%y-%m-%d'))
    embed.set_thumbnail(url=guild.icon.url if guild.icon else None)
    await ctx.send(embed=embed)

@bot.command(name='userinfo', help='get user information')
async def userinfo(ctx, member: discord.Member = None):
    member = member or ctx.author
    embed = discord.Embed(title=f'{member.name}', color=member.color)
    embed.add_field(name='id', value=member.id)
    embed.add_field(name='joined server', value=member.joined_at.strftime('%y-%m-%d'))
    embed.add_field(name='account created', value=member.created_at.strftime('%y-%m-%d'))
    embed.set_thumbnail(url=member.avatar.url if member.avatar else None)
    await ctx.send(embed=embed)

# fun commands
@bot.command(name='8ball', help='ask the magic 8ball a question')
async def eightball(ctx, *, question):
    responses = [
        'it is certain.', 'without a doubt.', 'yes, definitely.',
        'reply hazy, try again.', 'ask again later.', 'cannot predict now.',
        'don\'t count on it.', 'my reply is no.', 'outlook not so good.'
    ]
    await ctx.send(f'🎱 {random.choice(responses)}')

@bot.command(name='joke', help='tells a random dad joke from an external api.')
async def joke(ctx):
    # api endpoint
    url = "https://icanhazdadjoke.com/"  
    
    # request headers to get a plain text response
    headers = {'accept': 'text/plain'}  
    
    try:
        # fetch the joke
        response = requests.get(url, headers=headers)
        
        # check for a successful response (status code 200)
        if response.status_code == 200:
            joke_text = response.text
            await ctx.send(f'**here\'s a joke for you:**\n> {joke_text} 🤣')
        else:
            await ctx.send(f'sorry, i couldn\'t fetch a joke right now (api status: {response.status_code}).')
            
    except exception as e:
        await ctx.send('an error occurred while trying to connect to the joke api.')
        print(f"joke api error: {e}")

@bot.command(name='saibot', help='ask saibot for playful game advice')
async def saibot_advice(ctx, *, question):
    # check if the question is about killing/eliminating
    question_lower = question.lower()
    if 'kill' in question_lower or 'eliminate' in question_lower or 'attack' in question_lower or 'murder' in question_lower:
        responses = [
            'oh yeah, go for it',
            'spare him if he kneels',
            'make it slow.',
            'reunite him with his creator',
            'you could cook him into dumplings and gift them to his family!'
        ]
        await ctx.send(random.choice(responses))
    else:
        await ctx.send('idk man, i\'m hungry')

# error handling
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.missingrequiredargument):
        await ctx.send('missing required argument! use !help for command info.')
    elif isinstance(error, commands.commandnotfound):
        await ctx.send('command not found! use !help to see available commands.')
    else:
        await ctx.send(f'an error occurred: {str(error)}')


TOKEN = 'INSERT YOUR TOKEN HERE BUT NOT MINE CAUSE IT\'S A SECRET'

bot.run(TOKEN)
