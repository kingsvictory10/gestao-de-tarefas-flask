import os

from app import create_app


app = create_app(
    {
        "SECRET_KEY": os.environ.get("SECRET_KEY", "dev"),
    }
)


if __name__ == "__main__":
    app.run(debug=True)

