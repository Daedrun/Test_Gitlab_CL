"""
В этом файле будет ваше Flask-приложение
"""
from uuid import uuid4
from celery.result import GroupResult
from flask import Flask, request, jsonify
from celery import group
from my_celery import celery, celery_blur_image
from storage import subscribers

app = Flask(__name__)


@app.route('/subscribe', methods=['POST'])
def subscribe():
    email = request.form.get('email')
    if not email:
        return jsonify({'error': 'Missing email'}), 400
    subscribers.add(email)
    return jsonify({'message': f'{email} subscribed!'}), 201

@app.route('/blur', methods=['POST'])
def blur_images():
    email = request.form.get('email')
    files = request.files.getlist('images')

    if not files or not email:
        return jsonify({'error': 'Missing email or images'}), 400

    order_id = str(uuid4())

    images = []
    for f in files:
        f.save(f.filename)
        images.append(f.filename)

    task_group = group(# У меня проблема. Я понятия не имею как мне передать сюда result.id по которому потом можно достать этот файл в /status/, потому на email письмо придёт под левым id  и по логике это лажа. Если это не обязательно, то мне нужно это знать просто для чувства собственного удовлетворения Помогите, что мне делать? Я убил в этом id уже больше времени чем в остальном коде
        celery_blur_image.s(order_id, image_path, email)
        for image_path in images
    )

    result = task_group.apply_async()
    result.save()

    return jsonify({'group_id': result.id}), 202


@app.route('/status/<id>', methods=['GET'])
def get_group_status(id: str):
    result = GroupResult.restore(id, app=celery)

    if result is None:
        return jsonify({'error': 'Invalid id'}), 404

    total = len(result)
    completed = result.completed_count()

    return jsonify({
        'status': 'done' if completed == total else 'in_progress',
        'progress': completed / total if total else 0,
        'completed': completed,
        'total': total
    }), 200


@app.route('/unsubscribe', methods=['POST'])
def unsubscribe():
    email = request.form.get('email')
    if not email:
        return jsonify({'error': 'Missing email'}), 400

    if email in subscribers:
        subscribers.remove(email)
        return jsonify({'message': f'{email} unsubscribed!'}), 200
    else:
        return jsonify({'error': f'{email} is not subscribed'}), 404


if __name__ == '__main__':
    app.run(debug=True)
