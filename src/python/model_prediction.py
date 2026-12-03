import json 
from torch import load, tensor
import models
import numpy as np

LSTM = models.model
LSTM.load_state_dict(load("LSTM.pt", weights_only=True))
RNN = models.model2
RNN.load_state_dict(load("RNN.pt", weights_only=True))
# test and debug data
with open("test_data.json", "r") as file:
    data = json.load(file)
def predict(model, data):
    """Use Models to predict the next 15 days."""
    data_arr = np.zeros((len(list(data["Time Series (Daily)"].keys())),4),dtype=float)
    # for easier coding
    data = data["Time Series (Daily)"]
    for i,date in enumerate(data.keys()): 
        data_arr[i] = np.array([data[date]["1. open"],data[date]["2. high"],data[date]["3. low"],data[date]["4. close"]])
    data_arr = tensor(data_arr)
    result = model(data_arr) #TODO: fix
    print(result)
predict(LSTM,data)       
        