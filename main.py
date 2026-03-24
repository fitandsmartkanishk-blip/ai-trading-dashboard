from fetch_data import get_data
from indicators import add_indicators
from strategy import generate_signals
from train_model import train
from portfolio import evaluate_portfolio

print("STEP 1: Fetching data...")
get_data()

print("STEP 2: Adding indicators...")
add_indicators()

print("STEP 3: Generating signals...")
generate_signals()

print("STEP 4: Training models...")
train()

print("STEP 5: Portfolio evaluation...")
evaluate_portfolio()