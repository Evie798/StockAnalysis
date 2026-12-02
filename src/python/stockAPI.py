import requests
import json
with open("APIKEY.json", "r") as file:
    data = json.load(file)
APIKEY = "apikey=" + data["APIKEY"]

class ApiRequest():
    """Call stock API for data."""
    headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    def __init__(self,func,symbol,interval="60min",adjusted=True,ext_hours=True,month="2009-01",outsize="compact",dtype="json",entitlement="delayed"):
     """Make Class for calling the stock API. \n
        func: TIME_SERIES_DAILY or \n
        symbol: stock ticker \n
        interval: 60min or
     """
     self.urlstart = "https://www.alphavantage.co/query?"
     self.func=func
     self.symbol=symbol
     self.interval=interval
     self.adjusted = "true" if adjusted else "false"
     self.ext_hours = "true" if ext_hours else "false"
     self.month=month
     self.outsize=outsize
     self.dtype=dtype
     self.entitlement=entitlement

    def call(self):
       """Execute API call with given params."""
       url = self.urlstart+"function="+self.func+"&symbol="+self.symbol+"&"+self.interval+"&"+APIKEY+"&adjusted="+ self.adjusted +"&extended_hours="+self.ext_hours
       data = requests.get(url, headers=ApiRequest.headers).json()
       return data





