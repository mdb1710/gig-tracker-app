from tracker_app.extensions import db  # adjust if your app package is named differently
print(db.engine.url)