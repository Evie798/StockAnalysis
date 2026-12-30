import model_classes as models
import stockAPI
import DataPrep
import json
from random import sample
from torch import load,save,cat
from datetime import date

#list of stock tickers to train on
tickers = [
    # Mega-cap technology
    "AAPL", "MSFT", "NVDA", "GOOGL", "GOOG", "AMZN",
    "META", "TSLA", "AVGO", "ORCL", "CRM", "AMD",
    "INTC", "QCOM", "IBM", "ADBE", "NOW", "CSCO",
    "ACN", "INTU", "AMAT", "MU", "LRCX", "KLAC",
    "SNPS", "CDNS", "ADI", "TXN", "MRVL", "NXPI",
    "ANET", "DELL", "HPQ", "HPE", "SMCI", "PANW",
    "CRWD", "FTNT", "ZS", "NET", "DDOG", "MDB",
    "SNOW", "PLTR", "PATH", "TEAM", "WDAY", "ADSK",
    "ROP", "FICO", "MSI", "APH", "TEL", "GLW",

    # Internet, software & digital platforms
    "UBER", "ABNB", "BKNG", "DASH", "SHOP", "MELI",
    "SE", "PINS", "SNAP", "RDDT", "MTCH", "BMBL",
    "TTD", "ROKU", "SPOT", "NFLX", "DIS", "PARA",
    "WBD", "LYV", "EA", "TTWO", "RBLX", "U",
    "COIN", "HOOD", "SOFI", "AFRM", "PYPL", "XYZ",

    # Financials & banks
    "JPM", "BAC", "GS", "MS", "WFC", "V",
    "MA", "AXP", "BLK", "C", "SCHW", "USB",
    "PNC", "TFC", "COF", "DFS", "SYF", "BK",
    "STT", "NTRS", "CME", "ICE", "SPGI", "MCO",
    "MSCI", "CBOE", "AON", "MMC", "AJG", "PGR",
    "ALL", "TRV", "CB", "MET", "PRU", "AIG",
    "KKR", "BX", "APO", "ARES", "OWL", "RJF",

    # Healthcare & pharmaceuticals
    "LLY", "JNJ", "UNH", "ABBV", "MRK", "PFE",
    "AMGN", "ISRG", "GILD", "BMY", "REGN", "VRTX",
    "MDT", "SYK", "BSX", "ABT", "TMO", "DHR",
    "EW", "ZTS", "CI", "ELV", "HUM", "CVS",
    "MCK", "COR", "CAH", "HCA", "IQV", "DXCM",
    "IDXX", "ALGN", "RMD", "BIIB", "MRNA", "BNTX",
    "GEHC", "HOLX", "WAT", "ILMN", "TECH", "RVTY",

    # Consumer discretionary & retail
    "WMT", "COST", "HD", "LOW", "MCD", "NKE",
    "SBUX", "TGT", "TJX", "ROST", "LULU", "DECK",
    "ONON", "EL", "ULTA", "AZO", "ORLY", "TSCO",
    "F", "GM", "TM", "HMC", "RACE", "PHM",
    "DHI", "LEN", "NVR", "NKE", "MAR", "HLT",
    "RCL", "CCL", "NCLH", "EXPE", "CHWY", "EBAY",
    "ETSY", "CPNG", "CVNA", "KMX", "GPC", "BBY",

    # Consumer staples & food
    "KO", "PEP", "PG", "CL", "KMB", "GIS",
    "K", "CAG", "CPB", "HSY", "MDLZ", "MNST",
    "KDP", "STZ", "TAP", "KHC", "SJM", "HRL",
    "TSN", "ADM", "BG", "ELF", "CHD", "KR",
    "SYY", "USFD", "DG", "DLTR", "ACI",

    # Energy, oil & gas
    "XOM", "CVX", "COP", "EOG", "OXY", "SLB",
    "HAL", "BKR", "PSX", "VLO", "MPC", "FANG",
    "DVN", "APA", "EQT", "CTRA", "HES", "KMI",
    "WMB", "OKE", "ET", "EPD", "MPLX", "LNG",
    "FSLR", "ENPH", "SEDG", "RUN", "CEG", "VST",
    "NRG", "AES", "NEE", "DUK", "SO", "AEP",
    "EXC", "XEL", "ED", "D", "PCG", "CCJ",

    # Industrials, aerospace & defense
    "CAT", "GE", "HON", "BA", "RTX", "LMT",
    "NOC", "GD", "LHX", "TDG", "HWM", "TXT",
    "DE", "ETN", "EMR", "PH", "ITW", "ROK",
    "CARR", "OTIS", "IR", "CMI", "PCAR", "URI",
    "FAST", "GWW", "JCI", "AME", "XYL", "WM",
    "RSG", "UPS", "FDX", "UNP", "CSX", "NSC",
    "DAL", "UAL", "AAL", "LUV", "JBLU",

    # Telecom & infrastructure
    "TMUS", "VZ", "T", "CHTR", "CMCSA",
    "AMT", "CCI", "SBAC", "EQIX", "DLR",
    "IRM", "VICI", "PLD", "PSA", "O",

    # Materials, chemicals & mining
    "LIN", "APD", "SHW", "ECL", "NEM", "GOLD",
    "FCX", "SCCO", "AA", "NUE", "STLD", "CLF",
    "X", "MOS", "CF", "CTVA", "DOW", "DD",
    "PPG", "RPM", "IFF", "ALB", "MP",
]


# sample 10 random tickers
all_X_train = []
all_Y_train = []
all_X_val = []
all_Y_val = []

# deciders
all_X_train_dec = []
all_Y_train_dec = []
all_X_val_dec = []
all_Y_val_dec = []

for ticker in sample(tickers, 10):
    print("sampling ",ticker,"...")

    # gather data for tickers
    req = stockAPI.ApiRequest("TIME_SERIES_DAILY", ticker)
    data = req.call()


    if not data:
        print("no data recieved for ",ticker)
        continue
    
     # store training data in file
    with open("./training_data/"+ticker+"_"+str(date.today())+".json","w") as file:
        json.dump(data, file, indent=4)

    # standardize the data
    try:
        # get regression data
        X_train, X_val, Y_train, Y_val = DataPrep.prepare_data(data)
        # get decision data
        X_train_dec,X_val_dec,Y_train_dec,Y_val_dec = DataPrep.prepare_data(data, True)
    except (KeyError, ValueError):
        continue
    # fill regression arrays
    all_X_train.append(X_train)
    all_Y_train.append(Y_train)

    all_X_val.append(X_val)
    all_Y_val.append(Y_val)

    #fill decision arrays
    all_X_train_dec.append(X_train_dec)
    all_Y_train_dec.append(Y_train_dec)
    
    all_X_val_dec.append(X_val_dec)
    all_Y_val_dec.append(Y_val_dec)

# gather the training data into single batch
X_train_scaled = cat(all_X_train, dim=0)
Y_train_scaled = cat(all_Y_train, dim=0)

X_val_scaled = cat(all_X_val, dim=0)
Y_val_scaled = cat(all_Y_val, dim=0)

X_train_scaled_dec = cat(all_X_train_dec, dim=0)
Y_train_scaled_dec = cat(all_Y_train_dec, dim=0)

X_val_scaled_dec = cat(all_X_val_dec, dim=0)
Y_val_scaled_dec = cat(all_Y_val_dec, dim=0)

# load both models
LSTM = models.modelLSTM
LSTM.load_state_dict(load("models/LSTM.pt", weights_only=True))
RNN = models.modelRNN
RNN.load_state_dict(load("models/RNN.pt", weights_only=True))
CNN = models.modelCNN
CNN.load_state_dict(load("models/CNN.pt",weights_only=True))
CNN_decider = models.modelCNN
CNN_decider.load_state_dict(load("models/CNN_decider.pt",weights_only=True))

# train and save on random dataset of today
print("Training LSTM...")
models.train_model(LSTM,X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled)
save(LSTM.state_dict(),"models/LSTM.pt")

print("Training RNN...")
models.train_model(RNN,X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled)
save(RNN.state_dict(),"models/RNN.pt")

print("Training CNN...")
models.train_model(CNN,X_train_scaled.unsqueeze(1),X_val_scaled.unsqueeze(1),Y_train_scaled,Y_val_scaled)
save(CNN.state_dict(),"models/CNN.pt")

# Todo add BCE training to train function
print("Training CNN decider...")
models.train_model(CNN_decider,X_train_scaled_dec.unsqueeze(1),X_val_scaled_dec.unsqueeze(1),Y_train_scaled_dec,Y_val_scaled_dec)
save(CNN_decider.state_dict(),"models/CNN_decider.pt")
