import models
import stockAPI
import DataPrep
from random import choice
from torch import load,save
#list of stock tickers to train on
tickers=["AAPL","MSFT","IBM","TSLA","QQQ","KO","GTLB","NVDA","AMD","ANT","AMZN","GOOGL","PLTR"] #to be continued

# get a random dataset
req = stockAPI.ApiRequest("TIME_SERIES_DAILY", choice(tickers))
data = req.call()
if not data:
    raise ValueError("ERROR: No data recieved from API")
    
# standardize the data
X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled = DataPrep.prepare_data(data)

# load both models
LSTM = models.model
LSTM.load_state_dict(load("LSTM.pt", weights_only=True))
RNN = models.model2
RNN.load_state_dict(load("RNN.pt", weights_only=True))

# train and save on random dataset of today
models.train_model(LSTM,X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled)
save(LSTM.state_dict(),"LSTM.pt")
models.train_model(RNN,X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled)
save(RNN.state_dict(),"RNN.pt")
