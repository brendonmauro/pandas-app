import pandas as pd

df = pd.read_csv("data/fila_processamento.csv")

print("====== INFO =====")
print(df.info())

print("\n===== HEAD =====")
print(df.head())

print("\n===== STATS =====")
print(df.describe(include="all"))

print("\n=== STATUS COUNT ===")
print(df["status"].value_counts())

print("\n=== TIPOS ===")
print(df.dtypes)

df_ordenado = df.sort_values(
    by=["status","tentativas"],
    ascending=[True, False]
)

print(df_ordenado)

# Tipagem (isso evita bugs)
df["tentativas"] = df["tentativas"].astype(int)
df["status"] = df["status"].astype("category")

df_sid = df.set_index("id")
print(df_sid.loc[3])

status_mais_comum = df["status"].value_counts().idxmax()
quantidade = df["status"].value_counts().max()
print(status_mais_comum, quantidade)

# como adicionar colunas
#pode_reprocessar = (df["status"] == "Error") & (df["tentativas"] < 3)
#print(pode_reprocessar)
#df["pode_reprocessar"] = pode_reprocessar
#df.to_csv("output/fila_processamento_coluna_pode_rep.csv", index=False)