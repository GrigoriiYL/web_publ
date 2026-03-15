from flask import Flask, request, url_for

app = Flask(__name__)
cnt = 0


@app.route('/', methods=['POST', 'GET'])
def form_sample():
    if request.method == 'GET':
        return f'''<!DOCTYPE html>
                        <html lang="ru">
                        <head>
                          <meta charset="UTF-8">
                          <meta name="viewport" content="width=device-width, initial-scale=1.0">
                          <title>Carousel Bootstrap</title>
                          
                          <link rel="stylesheet" type="text/css" href="{url_for('static', filename='css/style_marc_carousel .css')}" />
                          <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
                        </head>
                        <body>
                        
                        <div id="myCarousel" class="carousel slide" data-bs-ride="carousel">
                            <div id="myCarousel" class="carousel slide" data-bs-ride="carousel">
                              <div class="carousel-indicators">
                                <button type="button" data-bs-target="#myCarousel" data-bs-slide-to="0" class="active"></button>
                                <button type="button" data-bs-target="#myCarousel" data-bs-slide-to="1"></button>
                                <button type="button" data-bs-target="#myCarousel" data-bs-slide-to="2"></button>
                              </div>
                            
                              <div class="carousel-inner">
                                <div class="carousel-item active">
                                  <img src="static/img/img1.png" class="d-block w-100" alt="...">
                                </div>
                                <div class="carousel-item">
                                  <img src="static/img/img2.png" class="d-block w-100" alt="...">
                                </div>
                                <div class="carousel-item">
                                  <img src="static/img/img3.png" class="d-block w-100" alt="...">
                                </div>
                              </div>
                            
                              <button class="carousel-control-prev" type="button" data-bs-target="#myCarousel" data-bs-slide="prev">
                                <span class="carousel-control-prev-icon" aria-hidden="true"></span>
                                <span class="visually-hidden">Previous</span>
                              </button>
                              <button class="carousel-control-next" type="button" data-bs-target="#myCarousel" data-bs-slide="next">
                                <span class="carousel-control-next-icon" aria-hidden="true"></span>
                                <span class="visually-hidden">Next</span>
                              </button>
                            </div>                          <div class="carousel-indicators">...</div>
                          <div class="carousel-inner">...</div>
                          <button class="carousel-control-prev" data-bs-target="#myCarousel" data-bs-slide="prev">...</button>
                          <button class="carousel-control-next" data-bs-target="#myCarousel" data-bs-slide="next">...</button>
                        </div>
                        
                        <!-- JS Bootstrap (в конце <body>) -->
                        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
                        </body>
                        </html>'''


if __name__ == '__main__':
    app.run(port=8080, host='127.0.0.1')
