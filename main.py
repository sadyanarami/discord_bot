import discord
from discord.ext import commands

from bs4 import BeautifulSoup
import requests
from html2image import Html2Image
from PIL import Image

import logging

bot = commands.Bot(command_prefix='!', intents=discord.Intents.all())


def parser():
    url = 'https://math-ege.sdamgia.ru/test?theme=79&print=true'
    page = requests.get(url)
    tasks = []
    soup = BeautifulSoup(page.text, "html.parser")
    all_task = soup.findAll('div', class_='prob_maindiv')
    for task in all_task:
        tasks.append(task.find('div', class_='pbody'))

    return tasks


def tskshtml_to_img(num):
    tskshtml = parser()
    hti = Html2Image()
    html = tskshtml[num]
    css = 'body {background: white;}'
    hti.screenshot(html_str=html, css_str=css, save_as='task.png')


@bot.command(name='task')
async def task(ctx, num):
    try:
        tskshtml_to_img(num - 1)
        img = Image.open('task.png')
        width, height = img.size
        new_image = img.crop((0, 0, width - 920, height - 880))
        new_image.save('task.png')
        await ctx.send(file=discord.File('out.png'))
    except Exception as e:
        logging.error(e)
        await ctx.send('иди нахуй')


bot.run('MTA0NjE3Njk5MjA0ODk4NDE4NA.GvyRbz.2V1anp5q_DxN-smuH1h9qEL_B2EyB3ipDjCTkQ')
