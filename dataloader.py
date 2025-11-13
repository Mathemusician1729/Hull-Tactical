import pandas as pd
import torch
from torch.utils.data import Dataset

train = pd.read_csv("train.csv")
test = pd.read_csv("test.csv")

# data cleaning 
# TODO Determine what each column means
# TODO Replace null values or do something about them based on that
# - idk what else?

# TODO After cleaning data, export to new csv
# Push that to git

# data loader for dev
# TODO work on dataloader
class stock_data(Dataset):
    def __init__(self, csv_path):
        self.dataframe = pd.read_csv(csv_path)
    
    def __len__(self):
        return len(self.dataframe)