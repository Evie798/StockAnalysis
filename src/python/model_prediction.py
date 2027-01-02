import json 
from torch import load, tensor,float32, cat
from DataPrep import prepare_prediction,prepare_data
import model_classes as models
import numpy as np

# load models
LSTM = models.modelLSTM
LSTM.load_state_dict(load("models/LSTM.pt", weights_only=True))
RNN = models.modelRNN
RNN.load_state_dict(load("models/RNN.pt", weights_only=True))
CNN = models.modelCNN
CNN.load_state_dict(load("models/CNN.pt", weights_only=True))
CNN_dec = models.modelCNN
CNN_dec.load_state_dict(load("models/CNN_decider.pt",weights_only=True))

# test and debug data TODO: remove
with open("test_data.json", "r") as file:
    data = json.load(file)


def predict(model:str, data:json, eval=False):
    """Use Models to predict the next 15 days.
    @param eval uses only the first 80% of the data if True
    @return prediction array
    """

    #prepare array for storing results
    result_arr = tensor(np.zeros((1,15,4)),dtype=float32)

    #put data in correct form
    data_arr,scaler = prepare_prediction(data,eval) 
   


    if model == "LSTM":
        model=LSTM
            # predict the next 15 days
        for i in range(15): 
            result, _, _ = model(data_arr) 
            result_arr[0][i] = data_arr[0][-1]+result
            data_arr = cat((data_arr,result_arr),dim=1)
        result_arr = scaler.inverse_transform(result_arr.detach().numpy().squeeze(0))
        return result_arr

    elif model == "RNN":
        model = RNN     
    # predict the next 15 days
        for i in range(15): 
            result = model(data_arr) 
            result_arr[0][i] = data_arr[0][-1]+result
            data_arr = cat((data_arr,result_arr),dim=1)
        result_arr = scaler.inverse_transform(result_arr.detach().numpy().squeeze(0))    
        return result_arr
    elif model == "CNN":
        model = CNN
        # transform array to make it fit in the model
        data_arr = data_arr[:, -20:, :]
        data_arr = data_arr.unsqueeze(1)
        for i in range(15): 
            result = model(data_arr) 

            # Remove channel dimension
            window = data_arr[0, 0]

            # Append prediction and keep the latest 20 days
            window = cat((window, result[0].unsqueeze(0)), dim=0)

            # Keep last 20 days and restore dimensions
            data_arr = window[-20:, :].unsqueeze(0).unsqueeze(0)
        result_arr = scaler.inverse_transform(result_arr.detach().numpy().squeeze(0))    
        return result_arr
    else:
        model = CNN_dec
        # transform array to make it fit in the model
        data_arr = data_arr[:, -20:, :]
        data_arr = data_arr.unsqueeze(1)
        # no for loop as its a decider and the regression stuff is too bad
        result = model(data_arr)
        return result.detach().numpy()




#debugging TODO: remove
#predict(data=data,model="CNN_dec")



       
        