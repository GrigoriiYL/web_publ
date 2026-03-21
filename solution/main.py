from data import db_session
from data.users import User
from data.jobs import Jobs


def main():
    db_sess = db_session.create_session()
    cap = User()
    cap.surname = 'Scott'
    cap.name = 'Ridley'
    cap.age = 21
    cap.position = 'captain'
    cap.speciality = 'research engineer'
    cap.address = 'module_1'
    cap.email = 'scott_chief@mars.org'
    db_sess.add(cap)
    db_sess.commit()


if __name__ == '__main__':
    db_session.global_init(f'db/mars_explorer.db')
    main()
