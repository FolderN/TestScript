import requests
import math


def find_last_page():
    # Выполняем GET-запрос
    response = requests.get('https://catfact.ninja/facts')

    # Проверяем, успешен ли запрос
    if response.status_code != 200:
        print(f"Ошибка при выполнении запроса: {response.status_code}")
        return None

    # Парсим количество фактов и количество фактов на странице
    data = response.json()
    total_facts = data['total']
    per_page = data['per_page']

    # Вычисляем последнюю страницу (округляем в большую сторону)
    last_page = math.ceil(total_facts / per_page)

    return last_page

def find_shortest(page):
    # Делаем GET по конкретной странице
    response = requests.get(f'https://catfact.ninja/facts?page={page}')

    # Проверяем, успешен ли запрос
    if response.status_code != 200:
        print(f"Ошибка при выполнении запроса по странице: {response.status_code}")
        return None

    # Парсим все факты на странице
    page_data = response.json()
    facts = page_data['data']

    # Находим самый короткий факт
    shortest_fact = min(facts, key=lambda x: len(x['fact']))

    return shortest_fact


def main():
    last_page = find_last_page()
    print(f"Последняя страница - {last_page}")
    shortest_fact = find_shortest(last_page)
    # print(f"Самый короткий факт на последней странице: {shortest_fact}")
    print(f"Самый короткий факт на последней странице - '{shortest_fact['fact']}' Его длина: {shortest_fact['length']} символов")

if __name__ == "__main__":
    main()