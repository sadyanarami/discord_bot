from main import bot
import discord

from PIL import Image
from logic import CreateImage


@bot.command(name='task')
async def task(ctx, num):
    try:
        CreateImage.tskshtml_to_img(num - 1)
        img = Image.open('task.png')
        width, height = img.size
        new_image = img.crop((0, 0, width - 920, height - 880))
        new_image.save('task.png')
        await ctx.send(file=discord.File('out.png'))
    except Exception as e:
        await ctx.send('иди нахуй' + e)
