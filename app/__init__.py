from flask import Flask
from app.routes import main
from app.config import Config
from app.database import init_db
import logging
import sys

def create_app():
    app = Flask(__name__, template_folder="../templates", static_folder="../static")
    app.config.from_object(Config)
    
    # Initialize database
    init_db(app)
    
    # Register routes
    app.register_blueprint(main)
    
    # Logging setup (stdout for CloudWatch/Loki)
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(logging.INFO)
    app.logger.addHandler(handler)
    
    @app.errorhandler(404)
    def not_found(e):
        app.logger.warning("404 - Resource Not Found")
        return {"error": "Not Found"}, 404

    @app.errorhandler(500)
    def internal_error(e):
        app.logger.error("500 - Internal Server Error")
        return {"error": "Internal Server Error"}, 500

    return app
