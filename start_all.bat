@echo off

start "Model Trainer" cmd /k "python src/python/model_training.py"
start "Python to JS" cmd /k "python src/python/PyToJs.py"
start "Node Server" cmd /k "npm start"
