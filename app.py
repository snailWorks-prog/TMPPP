from flask import Flask
from routes.main_routes import main_bp
from routes.stats_routes import stats_bp
from core.patterns.singleton import AppContext

app = Flask(__name__)
app.secret_key = 'super_secret'


context = AppContext()


app.register_blueprint(main_bp)
app.register_blueprint(stats_bp)

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)
