import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

# Step 1: Create dataset (sample data)
data = {
    'income': [50000, 30000, 10000, 20000, 60000, 25000, 40000],
    'expenses': [20000, 10000, 15000, 25000, 30000, 20000, 39000],
    'eligible': [1, 1, 0, 0, 1, 1, 0]  # 👈 IMPORTANT CHANGE
}

df = pd.DataFrame(data)

# Step 2: Features and target
X = df[['income', 'expenses']]
y = df['eligible']

# Step 3: Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Step 4: Save model
pickle.dump(model, open('model.pkl', 'wb'))

print("Model trained and saved successfully!")