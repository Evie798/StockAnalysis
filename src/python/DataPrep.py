from sklearn.preprocessing import StandardScaler
from torch import tensor,float32
import numpy as np


def prepare_prediction(data,eval=False):
    """Standardise Data, get correct format for the models and also return scaler for un-standardisation."""
    data_arr = np.zeros((len(list(data["Time Series (Daily)"].keys())),4),dtype=float)
    # for easier coding
    data = data["Time Series (Daily)"]
         
    for i,date in enumerate(data):   
        data_arr[i] = np.array([data[date]["1. open"],data[date]["2. high"],data[date]["3. low"],data[date]["4. close"]])
        if eval and i>40:
            break
    
    # order needs to be from oldest to newest
    np.flip(data_arr,axis=1)



    
    #scale the data
    scaler = StandardScaler()
    data_scaled = scaler.fit_transform(data_arr)

    #turn data into tensor for model prediction 
    data_scaled = tensor(data_scaled, dtype=float32)
    # our models want batched data
    data_scaled = data_scaled.unsqueeze(0)

    return data_scaled,scaler

def prepare_data(json,decision=False):
    """Prepare the inputs and outputs for evaluation of model training.
    @param decision chooses whether the model should regress or chose if it goes up or down
    @return scaled input train/val, scaled target train/val,
    """
    keys = list(json["Time Series (Daily)"].keys())
    keys.reverse()

    input_scaler = StandardScaler()
    target_scaler = StandardScaler()

    # sliding window 20 days, shape 20 previous days predict change to tmmrw in the next
    daycount=0
    trainX = np.zeros((max(0,len(keys)-20),20,4))
    trainY = np.zeros((max(0,len(keys)-20),4))
    sliding_window = []
    for key in keys:
    
        vector = list(json["Time Series (Daily)"][key].values())[0:4]
        if daycount >= 20:
            if not decision:
                trainY[daycount-20] = np.array(vector,dtype=float) - np.array(sliding_window[-1],dtype=float)
            else:
                # create mask to train with
                trainY[daycount-20] = np.array(np.array(vector,dtype=float) > np.array(sliding_window[-1],dtype=float),dtype=int)  
                print(trainY)  # debug
            trainX[daycount-20] = sliding_window
            sliding_window.append(vector)
            sliding_window = sliding_window[1:21]
        
        
        else:
            sliding_window.append(vector)
        daycount += 1    
      

    # turn data into tensors for torch
    trainX = tensor(trainX, dtype=float32)
    trainY = tensor(trainY, dtype=float32)   
    #splitting into training and validation sets
    split = int(len(trainX) * 0.8)

    X_train = trainX[:split]
    X_val = trainX[split:]

    Y_train = trainY[:split]
    Y_val = trainY[split:]

    # standardizing the Data
    input_scaler.fit(
        X_train.reshape(-1, 4)
    )

    X_train_scaled = input_scaler.transform(
        X_train.reshape(-1, 4)
    ).reshape(X_train.shape)

    X_val_scaled = input_scaler.transform(
        X_val.reshape(-1, 4)
    ).reshape(X_val.shape)
    

    Y_train_scaled = target_scaler.fit_transform(Y_train)
    
    Y_val_scaled = target_scaler.transform(Y_val)

    # conversion back to tensor (scaler returns numpy)
    X_train_scaled = tensor(X_train_scaled, dtype=float32)
    X_val_scaled = tensor(X_val_scaled, dtype=float32)
    Y_train_scaled = tensor(Y_train_scaled, dtype=float32)
    Y_val_scaled = tensor(Y_val_scaled, dtype=float32)

    # return data for evaluation
    if not decision:
        return X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled
    return X_train_scaled,X_val,Y_train_scaled,Y_val

