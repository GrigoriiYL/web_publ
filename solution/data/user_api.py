from flask import jsonify, make_response, request, Blueprint
from . import db_session
from .users import User

blueprint = Blueprint('user_api', __name__, template_folder='templates')


@blueprint.route('/api/users/', methods=['GET'])
def get_users():
    db_sess = db_session.create_session()
    users = db_sess.query(User).all()
    db_sess.close()
    return jsonify({
        'users':
            [item.to_dict(only=('id', 'surname', 'name', 'age', 'position', 'speciality', 'address', 'email')) for item
             in users]
    })


@blueprint.route('/api/users/<int:id>', methods=["GET"])
def get_one_user(id):
    db_sess = db_session.create_session()
    user = db_sess.get(User, id)
    db_sess.close()
    if not user:
        return make_response(jsonify({'error': 'Not found'}), 400)
    else:
        return jsonify({
            'user': user.to_dict(only=('surname', 'name', 'age', 'position', 'speciality', 'address', 'email'))
        })


@blueprint.route('/api/users/<int:id>', methods=["DELETE"])
def delete_user(id):
    db_sess = db_session.create_session()
    user = db_sess.get(User, id)
    if not user:
        return make_response(jsonify({'error': 'Not found'}), 404)
    else:
        db_sess.delete(user)
        db_sess.commit()
        db_sess.close()
        return jsonify({'success': 'OK'})


@blueprint.route('/api/users/', methods=['POST'])
def add_user():
    db_sess = db_session.create_session()
    if not all(
            [key in request.json for key in ['surname', 'name', 'age', 'position', 'speciality', 'address', 'email']]):
        return make_response(jsonify({'error': 'Bad request'}), 404)
    else:
        user = User()
        user.surname = request.json['surname']
        user.name = request.json['name']
        user.age = request.json['age']
        user.position = request.json['position']
        user.speciality = request.json['speciality']
        user.address = request.json['address']
        user.email = request.json['email']
        db_sess.add(user)
        db_sess.commit()
        db_sess.close()
        return jsonify({'success': 'OK'})


@blueprint.route('/api/users/<int:id>', methods=['PUT'])
def put_user(id):
    db_sess = db_session.create_session()
    user = db_sess.get(User, id)
    if not user:
        return make_response(jsonify({'error': 'Not found'}), 400)
    if not all([key in request.json for key in
                ['surname', 'name', 'age', 'position', 'speciality', 'address', 'email']]):
        return make_response(jsonify({'error': 'Bad request'}), 404)
    else:
        user.surname = request.json['surname']
        user.name = request.json['name']
        user.age = request.json['age']
        user.position = request.json['position']
        user.speciality = request.json['speciality']
        user.address = request.json['address']
        user.email = request.json['email']
        db_sess.commit()
        db_sess.close()
        return jsonify({'success': 'OK'})
