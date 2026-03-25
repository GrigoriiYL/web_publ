import flask
from main import app
from .jobs import Jobs
from . import db_session

blueprint = flask.Blueprint(
    'jobs_api',
    __name__,
    template_folder='templates'
)


@blueprint.route('/api/jobs/')
def get_jobs():
    db_sess = db_session.create_session()
    jobs = db_sess.query(Jobs).all()
    return flask.jsonify(
        {
            'jobs':
                [item.to_dict(only=('job', 'work_size', 'collaborators'))
                 for item in jobs]
        }
    )


@blueprint.route('/api/jobs/<int:job_id>/', methods=["GET"])
def get_one_job(job_id):
    db_sess = db_session.create_session()
    job = db_sess.get(Jobs, job_id)
    if not job:
        return flask.make_response(flask.jsonify({'error': 'Not found'}), 404)
    return flask.jsonify({
        'job': job.to_dict(only=('job', 'work_size', 'collaborators'))
    })
