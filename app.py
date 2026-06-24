import os
import sentry_sdk
from sentry_sdk.integrations.flask import FlaskIntegration
from flask import Flask

sentry_sdk.init(
    dsn=os.getenv("SENTRY_DSN"),
    integrations=[FlaskIntegration()],
    environment=os.getenv("FLASK_ENV", "development"),
    traces_sample_rate=1.0,
)

app = Flask(__name__)

@app.route("/")
def home():
    return "Application Flask en cours d'exécution"

