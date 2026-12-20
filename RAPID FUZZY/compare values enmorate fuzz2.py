from rapidfuzz import fuzz



cities = [
    'Tangier',
    'Tanger',
    'Casablanca',
    'Casa Blanca',
    'Marrakech',
    'Marrakesh',
    'Rabat',
    'Rabat City',
    'Fes',
    'Fez'
]
for index,city in enumerate(cities):
    for i in range(index+1,len(cities)):
        city2=cities[i]
        print(f"City{city},City{city2}:{fuzz.ratio(city,city2)}")