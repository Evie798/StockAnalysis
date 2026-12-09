@echo off

cd src/python/
start "Model Trainer" cmd /k "python model_training.py"
start "Python to JS" cmd /k "python PyToJs.py"
start "Node Server" cmd /k "npm start"
