from pymongo import MongoClient

client = MongoClient("mongodb+srv://JavierSandoval:homebrew2502@veterinaria.kn8m6ls.mongodb.net/?appName=veterinaria")

db = client['veterinaria']