import json 
from torch import load, tensor,float32
import model_classes as models
import numpy as np

LSTM = models.model
LSTM.load_state_dict(load("models/LSTM.pt", weights_only=True))
RNN = models.model2
RNN.load_state_dict(load("models/RNN.pt", weights_only=True))
# test and debug data
with open("test_data.json", "r") as file:
    data = json.load(file)
def predict(model, data):
    """Use Models to predict the next 15 days."""
    if model == "LSTM":
        model=LSTM
    else:
        model = RNN     
    data_arr = np.zeros((len(list(data["Time Series (Daily)"].keys())),4),dtype=float)
    # for easier coding
    data = data["Time Series (Daily)"]
    for i,date in enumerate(data.keys()): #TODO: reverse Data?  
        data_arr[i] = np.array([data[date]["1. open"],data[date]["2. high"],data[date]["3. low"],data[date]["4. close"]])
    data_arr = tensor(data_arr, dtype=float32)
    data_arr = data_arr.unsqueeze(0)
    result, hn, cn = model(data_arr) 
    return result # just one day for now
       
        