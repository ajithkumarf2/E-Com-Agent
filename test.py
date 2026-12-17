from app.db import init
from app.services.llm import respond

output= respond("You r a helpful assistent.","What is the capital of india?")
print("Response:",output)