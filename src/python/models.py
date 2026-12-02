import json
import numpy as np
from torch import nn, no_grad,optim, zeros
from sklearn.preprocessing import StandardScaler
import DataPrep
  
with open("test_data.json", "r") as file:
    data = json.load(file)
X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled = DataPrep.prepare_data(data)

class LSTMModel(nn.Module):
    def __init__(self, input_dim, hidden_dim, layer_dim, output_dim):
        super(LSTMModel, self).__init__()
        self.hidden_dim = hidden_dim
        self.layer_dim = layer_dim
        self.lstm = nn.LSTM(input_dim, hidden_dim, layer_dim, batch_first=True)
        self.fc = nn.Linear(hidden_dim, output_dim)

    def forward(self, x, h0=None, c0=None):
        if h0 is None or c0 is None:
            h0 = zeros(self.layer_dim, x.size(
                0), self.hidden_dim).to(x.device)
            c0 = zeros(self.layer_dim, x.size(
                0), self.hidden_dim).to(x.device)

        out, (hn, cn) = self.lstm(x, (h0, c0))
        out = self.fc(out[:, -1, :])  # Take last time step
        return out, hn, cn


class RNNModel(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super(RNNModel, self).__init__()
        self.hidden_size = hidden_size
        self.rnn = nn.RNN(input_size, hidden_size, batch_first=True)
        self.fc = nn.Linear(hidden_size, output_size)

    def forward(self, x):
        h0 = zeros(1, x.size(0), self.hidden_size).to(x.device)
        out, _ = self.rnn(x, h0)
        out = self.fc(out[:, -1, :])
        return out

# training left here for now
model = LSTMModel(input_dim=4, hidden_dim=100, layer_dim=5, output_dim=4)
model2 = RNNModel(input_size=4,hidden_size=40,output_size=4)

def train_model(model,X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled):
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)




    num_epochs = 200

    for epoch in range(num_epochs):


        model.train()

        optimizer.zero_grad()
        try:
            outputs, _, _ = model(X_train_scaled)
        except ValueError: # RNN model only returns a value
            outputs = model(X_train_scaled)    

        loss = criterion(outputs, Y_train_scaled)

        loss.backward()

        nn.utils.clip_grad_norm_( #exploding gradients solved
            model.parameters(), max_norm=1.0
        )

        optimizer.step()



        model.eval()

        with no_grad(): #disables calculation of gradients
            try:
                val_outputs, _, _ = model(X_val_scaled)
            except ValueError:
                val_outputs = model(X_val_scaled)
            val_loss = criterion(val_outputs, Y_val_scaled)



        if (epoch + 1) % 10 == 0:

            print(
                f"Epoch [{epoch+1}/{num_epochs}] "
                f"Training Loss: {loss.item():.6f} "
                f"Validation Loss: {val_loss.item():.6f}"
            )