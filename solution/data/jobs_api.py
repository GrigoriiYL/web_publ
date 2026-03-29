from flask import jsonify, make_response, request, Blueprint
from .jobs import Jobs
from . import db_session
import datetime as dt

blueprint = Blueprint(
    'jobs_api',
    __name__,
    template_folder='templates'
)


@blueprint.route('/api/jobs/')
def get_jobs():
    db_sess = db_session.create_session()
    jobs = db_sess.query(Jobs).all()
    return jsonify(
        {
            'jobs':
                [item.to_dict(only=('id', 'job', 'work_size', 'collaborators'))
                 for item in jobs]
        }
    )


@blueprint.route('/api/jobs/<int:job_id>/', methods=["GET"])
def get_one_job(job_id):
    db_sess = db_session.create_session()
    job = db_sess.get(Jobs, job_id)
    if not job:
        return make_response(jsonify({'error': 'Not found'}), 404)
    return jsonify({
        'job': job.to_dict(only=('job', 'work_size', 'collaborators'))
    })


@blueprint.route('/api/jobs', methods=['POST'])
def create_jobs():
    if not request.json:
        return make_response(jsonify({'error': 'Empty request'}), 400)
    elif not all(key in request.json for key in
                 ['job', 'work_size', 'collaborators', 'team_leader', 'start_date', 'end_date', 'is_finished']):
        return make_response(jsonify({'error': 'Bad request'}), 400)
    db_sess = db_session.create_session()
    job = Jobs(
        job=request.json['job'],
        work_size=request.json['work_size'],
        collaborators=request.json['collaborators'],
        team_leader=request.json['team_leader'],
        start_date=dt.datetime.fromisoformat(request.json['start_date']),
        end_date=dt.datetime.fromisoformat(request.json['end_date']),
        is_finished=request.json['is_finished']
    )
    db_sess.add(job)
    db_sess.commit()
    db_sess.close()
    return jsonify({'Работа создана': True})


@blueprint.route('/api/jobs/<int:id>/', methods=['DELETE'])
def delete_job(id):
    db_sess = db_session.create_session()
    job = db_sess.get(Jobs, id)
    if not job:
        return make_response(jsonify({'error': 'Not found'}), 404)
    db_sess.delete(job)
    db_sess.commit()
    db_sess.close()
    return jsonify({'success': 'OK'})


@blueprint.route('/api/jobs/<int:id>/', methods=['PUT'])
def put_job(id):
    db_sess = db_session.create_session()
    job = db_sess.get(Jobs, id)
    if not job:
        return make_response(jsonify({'error': 'Not found'}), 400)
    elif not all(key in request.json for key in
                 ['job', 'work_size', 'collaborators', 'team_leader', 'start_date', 'end_date', 'is_finished']):
        return make_response(jsonify({'error': 'Bad request, not all keys'}), 400)
    else:
        job.job = request.json['job']
        job.work_size = request.json['work_size']
        job.collaborators = request.json['collaborators']
        job.team_leader = request.json['team_leader']
        job.start_date = dt.datetime.fromisoformat(request.json['start_date'])
        job.end_date = dt.datetime.fromisoformat(request.json['end_date'])
        job.is_finished = request.json['is_finished']
        db_sess.commit()
        db_sess.close()
        return jsonify({'success': 'OK'})
