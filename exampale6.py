"""
#pip install pandas
pip:python index pakage :this is a package manager.
    using of pip we can install 3rd party modules in python.


    pandas come in 2 building blocs


    1)series:which is contain column records only
    2)dataframe:which is contain row and column in tabel format
"""
import pandas as pd

fruits_product=pd.Series(
    [30,54,67,89,34],
    index=["kiwi","apple","banana","grapes","coco"],
)

print(fruits_product)
print("#### ANALYSIS ####")

print(f"highest SELING ITEM::{fruits_product.idxmax()} - {fruits_product.max()}")
print(f"lowest selling unit::{fruits_product.idxmin() - {fruits_product.min}}")


print(f"total unit sold:::{fruits_product.sum()}")

print(f"AVG:::{fruits_product.mean()}")