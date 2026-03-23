from flask import Flask
from routes.upload import upload_bp   # 👈 add this4
from routes.download import download_bp

def create_app():
    app = Flask(__name__)

    app.register_blueprint(upload_bp)  # 👈 register route
    
    app.register_blueprint(download_bp)  # 👈 register route

    @app.route('/')
    def home():
        return {"message": "ClipSync Server Running 🚀"}

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)