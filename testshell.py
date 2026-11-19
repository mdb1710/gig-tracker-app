from wsgi import app
from tracker_app.extensions import db

with app.app_context():
    result = db.session.execute(db.text("PRAGMA table_info(user);"))
    for row in result:
        print(row)