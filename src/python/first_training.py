from model_classes import modelCNN,train_model
from DataPrep import prepare_data
from torch import save,zeros
from os import listdir
import json


# import a model and train it on files in /training_data
for path in listdir("./training_data"):

    # iterate through every file
    with open("./training_data/"+path,"r") as file:
        data = json.load(file)

    # prepare training data    
    try:
        X_train,X_val,Y_train,Y_val = prepare_data(data,True)
    except KeyError:
        print(path)
        continue    

    # unsqueeze to define 1 input channel
    X_train = X_train.unsqueeze(1)
    X_val = X_val.unsqueeze(1)
    

    # train
    train_model(modelCNN,X_train,X_val,Y_train,Y_val)

# save result
save(modelCNN.state_dict(),"CNN_decider.pt")