from requests import get, post
import datetime as dt

print(post('http://127.0.0.1:8080/api/jobs', json={}).json())
print(post('http://127.0.0.1:8080/api/jobs', json={
    'job': "Тестирование апи2",
    'work_size': 1,
    'collaborators': '1, 2, 3',
    'team_leader': 1,
    'start_date': str(dt.datetime.now()),
    'end_date': str(dt.datetime.now()),
    'is_finished': False
}).json())
print(post('http://127.0.0.1:8080/api/jobs', json={
    'work_size': 1,
    'collaborators': '1, 2, 3',
    'team_leader': 1,
    'start_date': str(dt.datetime.now()),
    'end_date': str(dt.datetime.now()),
    'is_finished': False
}).json())

print(post('http://127.0.0.1:8080/api/jobs', json={
    'work_size': 1,
    'collaborators': '1, 2, 3',
    'team_leader': 1,
    'start_date': 123,
    'end_date': str(dt.datetime.now()),
    'is_finished': False
}).json())
print(get('http://127.0.0.1:8080/api/jobs').json())
