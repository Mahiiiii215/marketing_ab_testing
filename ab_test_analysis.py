
import pandas as pd
from scipy.stats import ttest_ind

df = pd.read_csv("ab_campaign.csv")

groupA = df[df["Campaign"]=="A"]["ConversionRate"]
groupB = df[df["Campaign"]=="B"]["ConversionRate"]

stat,p = ttest_ind(groupA,groupB)

print("p-value:",p)
