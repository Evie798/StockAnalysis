import json
import numpy as np
import torch 
from sklearn.preprocessing import StandardScaler
  
with open("test_data.json", "r") as file:
    data = json.load(file)

keys = list(data["Time Series (Daily)"].keys())
keys.reverse()

target_scaler = StandardScaler()

# sliding window 20 days
daycount=0
trainX = np.zeros((len(keys)-20,20,5))
trainY = np.zeros((len(keys)-20,5))
sliding_window = []
for key in keys:
    
    vector = list(data["Time Series (Daily)"][key].values())
    if daycount >= 20:
        trainY[daycount-20] = np.array(vector,dtype=float) - np.array(sliding_window[-1],dtype=float)
        trainX[daycount-20] = sliding_window
        sliding_window.append(vector)
        sliding_window = sliding_window[1:21]
        #target_scaler.fit(sliding_window)
        
        
    else:
        sliding_window.append(vector)
    daycount += 1    
      
trainX = torch.tensor(trainX, dtype=torch.float32)
trainY = torch.tensor(trainY, dtype=torch.float32)           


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

model = LSTMModel(input_dim=5, hidden_dim=100, layer_dim=5, output_dim=5)
criterion = torch.nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

num_epochs = 100
#h0, c0 = None, None

for epoch in range(num_epochs):
    model.train()
    optimizer.zero_grad()

    outputs, _, _ = model(trainX)

    loss = criterion(outputs, trainY)
    loss.backward()
    optimizer.step()

   # h0, c0 = h0.detach(), c0.detach()

    if (epoch + 1) % 10 == 0:
        print(f'Epoch [{epoch+1}/{num_epochs}], Loss: {loss.item():.4f}')