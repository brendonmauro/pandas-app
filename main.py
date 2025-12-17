import pandas as pd

df = pd.read_csv("data/fila_processamento.csv")

print("====== INFO =====")
print(df.info())

print("\n===== HEAD =====")
print(df.head())

print("\n===== STATS =====")
print(df.describe(include="all"))

pode_reprocessar = (df["status"] == "Error") & (df["tentativas"] < 3)

print(pode_reprocessar)

df["pode_reprocessar"] = pode_reprocessar

df.to_csv("output/fila_processamento_coluna_pode_rep.csv", index=False)