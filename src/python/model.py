import json
import numpy as np
import torch 
from sklearn.preprocessing import StandardScaler
  
with open("test_data.json", "r") as file:
    data = json.load(file)

keys = list(data["Time Series (Daily)"].keys())
keys.reverse()

input_scaler = StandardScaler()
target_scaler = StandardScaler()

# sliding window 20 days
daycount=0
trainX = np.zeros((len(keys)-20,20,4))
trainY = np.zeros((len(keys)-20,4))
sliding_window = []
for key in keys:
    
    vector = list(data["Time Series (Daily)"][key].values())[0:4]
    if daycount >= 20:
        trainY[daycount-20] = np.array(vector,dtype=float) - np.array(sliding_window[-1],dtype=float)
        trainX[daycount-20] = sliding_window
        sliding_window.append(vector)
        sliding_window = sliding_window[1:21]
        
        
    else:
        sliding_window.append(vector)
    daycount += 1    
      
trainX = torch.tensor(trainX, dtype=torch.float32)
trainY = torch.tensor(trainY, dtype=torch.float32)   

split = int(len(trainX) * 0.8)

X_train = trainX[:split]
X_val = trainX[split:]

Y_train = trainY[:split]
Y_val = trainY[split:]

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


class LSTMModel(torch.nn.Module):
    def __init__(self, input_dim, hidden_dim, layer_dim, output_dim):
        super(LSTMModel, self).__init__()
        self.hidden_dim = hidden_dim
        self.layer_dim = layer_dim
        self.lstm = torch.nn.LSTM(input_dim, hidden_dim, layer_dim, batch_first=True)
        self.fc = torch.nn.Linear(hidden_dim, output_dim)

    def forward(self, x, h0=None, c0=None):
        if h0 is None or c0 is None:
            h0 = torch.zeros(self.layer_dim, x.size(
                0), self.hidden_dim).to(x.device)
            c0 = torch.zeros(self.layer_dim, x.size(
                0), self.hidden_dim).to(x.device)

        out, (hn, cn) = self.lstm(x, (h0, c0))
        out = self.fc(out[:, -1, :])  # Take last time step
        return out, hn, cn

model = LSTMModel(input_dim=4, hidden_dim=100, layer_dim=5, output_dim=4)
criterion = torch.nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

num_epochs = 100
#h0, c0 = None, None

num_epochs = 200

for epoch in range(num_epochs):


    model.train()

    optimizer.zero_grad()

    outputs, _, _ = model(X_train)

    loss = criterion(outputs, Y_train)

    loss.backward()

    torch.nn.utils.clip_grad_norm_( #exploding gradients solved
        model.parameters(), max_norm=1.0
    )

    optimizer.step()



    model.eval()

    with torch.no_grad(): #disables calculation of gradients

        val_outputs, _, _ = model(X_val)

        val_loss = criterion(val_outputs, Y_val)



    if (epoch + 1) % 10 == 0:

        print(
            f"Epoch [{epoch+1}/{num_epochs}] "
            f"Training Loss: {loss.item():.6f} "
            f"Validation Loss: {val_loss.item():.6f}"
        )