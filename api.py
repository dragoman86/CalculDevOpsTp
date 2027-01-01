import os
import redis
from flask import Flask, jsonify
from app import addition

api = Flask(__name__)
# On récupère l'hôte Redis depuis une variable d'environnement. Par défaut : "localhost"
cache = redis.Redis(host=os.getenv("REDIS_HOST", "localhost"), port=6379)

@api.get("/health")
def health():
    return jsonify(status="ok")

@api.get("/add/<int:a>/<int:b>")
def add(a, b):
    # Incrémente le compteur "calculs" dans Redis à chaque appel
    count = cache.incr("calculs")
    return jsonify(result=addition(a, b), calculs=count)

# Un commentaire pour tester Etape 4 ! 
# Ajouter un deusième  commentaire pour tester reconstruction! 