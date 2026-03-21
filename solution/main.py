from data import db_session
from data.users import User
from data.jobs import Jobs
import datetime as dt


def main():
    db_sess = db_session.create_session()
    job = Jobs()
    job.team_leader = 1
    job.job = 'deployment of residential modules 1 and 2'
    job.work_size = 15
    job.collaborators = '2, 3'
    job.start_date = dt.datetime.now()
    db_sess.add(job)
    db_sess.commit()


if __name__ == '__main__':
    db_session.global_init(f'db/mars_explorer.db')
    main()
