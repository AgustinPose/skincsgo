import logging, os
from flask import Flask
from flask_cors import CORS
from .api import api_bp
from .config import Config

def create_app():
  app = Flask(__name__)
  app.config.from_object(Config())

  origins = app.config.get('ALLOWED_ORIGINS') or '*'
  if isinstance(origins, str):
    origins = [o.strip() for o in origins.split(',') if o.strip()]
  CORS(app, resources={r"/api/*": {"origins": origins}})

  logging.basicConfig(level=getattr(logging, app.config.get('LOG_LEVEL', 'INFO')))

  @app.get('/healthz')
  def healthz():
    return {"status": "ok"}, 200

  app.register_blueprint(api_bp)
  return app
