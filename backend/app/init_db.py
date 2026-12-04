from backend.app.database import Base, engine
from backend.app import models
from backend.app.networking import network_models
Base.metadata.create_all(bind=engine)

print("Database tables created")