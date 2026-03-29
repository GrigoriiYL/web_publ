from requests import get, post, delete, put
import pprint
import datetime as dt


pprint.pprint(get('http://127.0.0.1:8080/api/users/').json())
pprint.pprint(get('http://127.0.0.1:8080/api/users/1').json())
pprint.pprint(post('http://127.0.0.1:8080/api/users', json={
    'surname': 'Scott',
    'name': 'Riedly',
    'age': 28,
    'position': 'Помощник капитана',
    'speciality': 'Пилот космолёта',
    'address': 'module_3',
    'email': 'Riedly@marsemail'
}).json())
pprint.pprint(put('http://127.0.0.1:8080/api/users/3', json={
    'surname': 'Scott',
    'name': 'Меняем имя через апи',
    'age': 28,
    'position': 'Помощник капитана',
    'speciality': 'Пилот космолёта',
    'address': 'module_3',
    'email': 'Riedly@marsemail'
}).json())
pprint.pprint(get('http://127.0.0.1:8080/api/users/').json())
pprint.pprint(delete('http://127.0.0.1:8080/api/users/3').json())
pprint.pprint(get('http://127.0.0.1:8080/api/users/').json())

