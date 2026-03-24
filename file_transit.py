from flask import Flask, request, url_for

app = Flask(__name__)
cnt = 0


@app.route('/', methods=['POST', 'GET'])
def form_sample():
    if request.method == 'GET':
        return f'''<!doctype html>
                        <html lang="en">
                          <head>
                            <meta charset="utf-8">
                            <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
                            <link rel="stylesheet"
                            href="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0-beta1/dist/css/bootstrap.min.css"
                            integrity="sha384-giJF6kkoqNQ00vy+HMDP7azOuL0xtbfIcaT9wjKHr8RbDVddVHyTfAAsrekwKmP1"
                            crossorigin="anonymous">
                            <link rel="stylesheet" type="text/css" href="{url_for('static', filename='css/file_load_form.css')}" />
                            <title>Пример формы</title>
                          </head>
                          <body>
                            <h1>Загрузка файлов</h1>
                            <div>
                                <form class="login_form" enctype="multipart/form-data" method="post">    
                                    <div class="form-group">
                                        <label for="photo">Выберите файлы</label>
                                        <input type="file" class="form-control-file" id="photo" name="file" multiple>
                                    </div>
                                    <button type="submit" class="btn btn-primary">Отправить</button>
                                </form>
                            </div>
                          </body>
                        </html>'''
    elif request.method == 'POST':
        f = request.files.getlist('file')
        for cnt, el in enumerate(f):
            el.save(f'static/img/{el.filename}')
        return """<h1>Файлы отправлены корректно</h1>"""


if __name__ == '__main__':
    app.run(port = 8080, host='0.0.0.0')
