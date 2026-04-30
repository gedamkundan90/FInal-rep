import os

from dotenv import load_dotenv

load_dotenv()

from app import create_app

config_name = os.environ.get("FLASK_ENV", "development")
if config_name == "production":
    config_name = "production"
else:
    config_name = "development"

app = create_app(config_name)

if __name__ == "__main__":
    app.run(debug=True)
