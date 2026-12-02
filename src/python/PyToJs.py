from flask import Flask, jsonify
from flask import make_response
import stockAPI

app = Flask(__name__)

Request = stockAPI.ApiRequest("TIME_SERIES_DAILY","IBM")

@app.route("/<string:ticker>",methods=["GET"])
def home(ticker):
    Request.symbol = ticker
    print("calling API for "+ticker+"...")
    return jsonify(Request.call())
@app.route("/<string:ticker>/<string:model>",methods=["GET"])
def call_model(ticker,model):
    pass


if __name__ == "__main__":
    app.run(debug = True,port=5000) #port 5000
