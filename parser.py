from bs4 import BeautifulSoup
import requests


def parser():
    url = 'https://math-ege.sdamgia.ru/test?theme=79&print=true'
    page = requests.get(url)
    tasks = []
    soup = BeautifulSoup(page.text, "html.parser")
    all_task = soup.findAll('div', class_='prob_maindiv')
    for task in all_task:
        tasks.append(task.find('div', class_='pbody'))

    return tasks
