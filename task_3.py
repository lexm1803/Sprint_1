world_champions = {
    2002: 'Бразилия',
    2006: 'Италия',
    2010: 'Испания',
    2014: 'Германия',
    2018: 'Франция',
}

world_champions[2022] = 'Аргентина'

for key, value in world_champions.items():
    print(key, '-', value)

country = 'Италия'

for key, value in world_champions.items():
    if value == 'Италия' and (key >= 2001 and key <= 2100):
        print(value, 'становилась чемпионом мира по футболу в 21 веке!')
    if value == 'Италия' and (key <= 2001 and key >= 2100):
        print(value, 'не выигрывала чемпионат мира по футболу в 21 веке!')