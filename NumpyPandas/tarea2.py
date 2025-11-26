import pandas as pd

df2=pd.read_csv("https://gist.githubusercontent.com/curran/a08a1080b88344b0c8a7/raw/0e7a9b0a5d22642a06d3d5b9bcbad9890c8ee534/iris.csv")
print (df2.head())
print (df2.size)
print (df2.shape)
print (df2.tail())
print (df2.columns)
df2.columns=["largo_sepalo", "ancho_sepalo", "largo_petalo", "ancho_petalo", "especie"]
print (df2.head())
print (df2[["columna1","columna3"]])
print (df2[df2["columna1"]>2])
print(df2.isna().sum())