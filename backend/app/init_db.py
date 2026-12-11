from app.database import Base, engine
from app import models
from app.networking import network_models
Base.metadata.create_all(bind=engine)

print("Database tables created")