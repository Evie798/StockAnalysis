import model_classes as models
import stockAPI
import DataPrep
import json
from random import choice
from torch import load,save
from datetime import date

#list of stock tickers to train on
tickers = [
    "AAPL", "MSFT", "NVDA", "GOOGL", "AMZN",
    "META", "TSLA", "AVGO", "ORCL", "CRM",
    "AMD", "INTC", "QCOM", "IBM", "ADBE",
    "JPM", "BAC", "GS", "MS", "WFC",
    "V", "MA", "AXP", "BLK", "C",
    "LLY", "JNJ", "UNH", "ABBV", "MRK",
    "PFE", "AMGN", "ISRG",
    "WMT", "COST", "HD", "MCD", "NKE",
    "KO", "PEP", "PG", "DIS", "NFLX",
    "XOM", "CVX", "CAT", "GE", "HON",
    "BA", "RTX", "TMUS", "VZ", "T",
    "PLTR", "UBER", "ABNB", "SPY", "QQQ"
]

# get a random dataset
ticker = choice(tickers)
req = stockAPI.ApiRequest("TIME_SERIES_DAILY", ticker)
data = req.call()
if not data:
    raise ValueError("ERROR: No data recieved from API")

# store training data in file
with open("./training_data/"+ticker+"_"+str(date.today())+".json","w") as file:
    json.dump(data, file, indent=4)

# standardize the data
X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled = DataPrep.prepare_data(data)

# load both models
LSTM = models.model
LSTM.load_state_dict(load("models/LSTM.pt", weights_only=True))
RNN = models.model2
RNN.load_state_dict(load("models/RNN.pt", weights_only=True))

# train and save on random dataset of today
print("Training LSTM...")
models.train_model(LSTM,X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled)
save(LSTM.state_dict(),"LSTM.pt")
print("Training RNN...")
models.train_model(RNN,X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled)
save(RNN.state_dict(),"RNN.pt")
