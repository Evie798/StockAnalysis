import json 
from torch import load, tensor,float32, cat
from DataPrep import prepare_prediction
import model_classes as models
import numpy as np
# load models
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
        data_arr,scaler = prepare_prediction(data)
        result_arr = tensor(np.zeros((1,15,4)),dtype=float32)
            
        
            # predict the next 15 days
        for i in range(15): 
            result, _, _ = model(data_arr) 
            result_arr[0][i] = data_arr[0][-1]+result
            data_arr = cat((data_arr,result_arr),dim=1)
        result_arr = scaler.inverse_transform(result_arr.detach().numpy().squeeze(0))
        return result_arr
    else:
        model = RNN     

    data_arr,scaler = prepare_prediction(data)
    result_arr = tensor(np.zeros((1,15,4)),dtype=float32)
    

    # predict the next 15 days
    for i in range(15): 
        result = model(data_arr) 
        result_arr[0][i] = data_arr[0][-1]+result
        data_arr = cat((data_arr,result_arr),dim=1)
    result_arr = scaler.inverse_transform(result_arr.detach().numpy().squeeze(0))    
    return result_arr 
#predict(data=data,model="LSTM")



       
        