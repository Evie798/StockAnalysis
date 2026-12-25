import numpy as np
from torch import nn, no_grad,optim, zeros, flatten
from sklearn.preprocessing import StandardScaler

  

class CNNModel(nn.Module):
    def __init__(self):
        super(CNNModel, self).__init__()
        self.conv1 = nn.Conv2d(1, 16, kernel_size=(3, 2))
        self.conv2 = nn.Conv2d(16, 32, kernel_size=(2, 1))
        self.pool = nn.MaxPool2d(kernel_size=(2, 1))
        self.fc1 = nn.Linear(32*4*3, 120)
        self.fc2 = nn.Linear(120, 84)
        self.fc3 = nn.Linear(84, 4)

    def forward(self, x):
        x = self.pool(nn.functional.relu(self.conv1(x)))
        x = self.pool(nn.functional.relu(self.conv2(x)))
        x = flatten(x, start_dim=1)
        x = nn.functional.relu(self.fc1(x))
        x = nn.functional.relu(self.fc2(x))
        x = self.fc3(x)
        return x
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
modelLSTM = LSTMModel(input_dim=4, hidden_dim=100, layer_dim=5, output_dim=4)
modelRNN = RNNModel(input_size=4,hidden_size=40,output_size=4)
modelCNN = CNNModel()

def train_model(model,X_train_scaled,X_val_scaled,Y_train_scaled,Y_val_scaled,lr=0.0001):
    """Train a model using MS loss."""
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=lr)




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