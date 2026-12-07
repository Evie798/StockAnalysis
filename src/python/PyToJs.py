from flask import Flask, jsonify
from flask import make_response
import stockAPI
import model_prediction
import json

app = Flask(__name__)

Request = stockAPI.ApiRequest("TIME_SERIES_DAILY","IBM")

# debug data
with open("test_data.json", "r") as file:
    data = json.load(file)

@app.route("/<string:ticker>",methods=["GET"])
def home(ticker):
    """Recieve the prices of the last 60 days of given ticker."""
    Request.symbol = ticker
    print("calling API for "+ticker+"...")
#    return jsonify(Request.call())
    return data # TODO: remove when done
@app.route("/<string:ticker>/<string:model>",methods=["GET"])
def call_model(ticker,model):
    """Call a Model of choice to get its prediction for the next days.
    model = String 'LSTM' or 'RNN'
    ticker = String
    """
    Request.symbol=ticker
    #data = Request.call()
    
    prediction = model_prediction.predict(model,data)
    prediction = prediction.tolist() # make it JSON serializable
    return jsonify({
        "stock_data": data,
        "prediction": prediction
    }) # merging two APIreq files to save a call


if __name__ == "__main__":
    app.run(debug = True,port=5000) #port 5000
