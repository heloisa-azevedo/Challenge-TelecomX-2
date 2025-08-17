# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import make_column_transformer
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.linear_model import LogisticRegression
from imblearn.over_sampling import SMOTE
from imblearn.under_sampling import NearMiss
from imblearn.pipeline import Pipeline
from sklearn.metrics import classification_report, ConfusionMatrixDisplay, confusion_matrix
# %%
dados = pd.read_csv('./data/df_limp.csv')
# %%
dados.describe(include=['object'])
# %%
dados['Churn'].value_counts()

# %%
dados_ativos_proporcao = (dados['Churn'].value_counts() / len(dados)) * 100
dados_ativos_proporcao
# %%
# %%
dados.corr(numeric_only=True)["Churn"].sort_values(ascending = False)
# %%

plt.figure(figsize=(12, 8))
sns.heatmap(dados.corr(numeric_only=True), annot = True, cmap='coolwarm', center=0)
plt.title("Matriz de Correlação")
plt.show()
# %%
# tirando colunas irrelevantes
dados_clean = dados.drop(columns = ['customerID', 'PaperlessBilling', 'Charges.Daily'])


x = dados_clean.drop(columns = ['Churn'])
y = dados_clean["Churn"]

x_colunas = x.columns

var_categoricas = ['gender', 'InternetService', 'Contract', 'PaymentMethod']
# %%
one_hot = make_column_transformer(
    (OneHotEncoder(drop= 'if_binary'),
     var_categoricas
     ),
    remainder = 'passthrough',
    sparse_threshold = 0
)

x = one_hot.fit_transform(x)
# %%
# dados de treino e teste
x_treino, x_teste, y_treino, y_teste = train_test_split(x, y,  stratify=y, test_size = 0.3, random_state = 42)
# %%
# avaliação dos modelos
def get_best_depth(model ,max_i:int) -> pd.DataFrame:
  resultado_score = []

  for i in range(1, max_i):
    model_instance = model(max_depth=i, random_state = 5)
    model_instance.fit(x_treino, y_treino)
    score = model_instance.score(x_teste, y_teste)
    resultado_score.append(score)

  df = pd.DataFrame(resultado_score, index=range(1, max_i), columns=["score"]) \
  .sort_values(by="score", ascending=False)

  return df

def get_best_n_neighbors(model, max_i:int) -> pd.DataFrame:
  resultado_score = []
  for i in range(1,max_i):
    knn = model(n_neighbors=i)
    knn.fit(x_treino_normalizado, y_treino)
    score = knn.score(x_teste_normalizado, y_teste)
    resultado_score.append(score)

  df = pd.DataFrame(resultado_score, index=range(1, max_i), columns=["score"]) \
  .sort_values(by="score", ascending=False)

  return df

# %%
# Dummy
dummy = DummyClassifier(random_state =5)
dummy.fit(x_treino, y_treino)
dummy.score(x_teste, y_teste)
# %%
# árvore de decisão
get_best_depth(DecisionTreeClassifier, 15)

# %%
# RandomForest
rf = RandomForestClassifier(random_state = 5)
rf.fit(x_treino, y_treino)
rf.score(x_teste, y_teste)
# %%
get_best_depth(RandomForestClassifier, 15)
# %%
# KNN
normalizacao = MinMaxScaler()
x_treino_normalizado = normalizacao.fit_transform(x_treino)
x_teste_normalizado = normalizacao.transform(x_teste)

# %%
knn = KNeighborsClassifier()
knn.fit(x_treino_normalizado, y_treino)
knn.score(x_teste_normalizado, y_teste)

# %%

get_best_n_neighbors(KNeighborsClassifier, 15)
# %%
# Logistic Regression
scaler = StandardScaler()
x_treino_normalizado = scaler.fit_transform(x_treino)
x_teste_normalizado = scaler.transform(x_teste)
# %%
lr = LogisticRegression(random_state = 5)
lr.fit(x_treino_normalizado, y_treino)
lr.score(x_teste_normalizado, y_teste)
# %%
# Avaliando modelos
# oversample
smote = SMOTE()
x_treino_resample, y_treino_resample = smote.fit_resample(x_treino, y_treino)

# %%
display(y_treino.value_counts())
display(y_treino_resample.value_counts())

# %%
imb_pipeline_over = Pipeline([
    ("standard_scaler", StandardScaler()),
    ("smote", SMOTE()),
    ("logistic_regression", LogisticRegression(random_state = 5))
])

imb_pipeline_over.fit(x_treino, y_treino)
imb_pipeline_over.score(x_teste, y_teste)

# %%
# undersample
imb_pipeline_under = Pipeline([
    ("standard_scaler", StandardScaler()),
    ("nearmiss", NearMiss(version=3)),
    ("logistic_regression", LogisticRegression(random_state = 5))
])

imb_pipeline_under.fit(x_treino, y_treino)
imb_pipeline_under.score(x_teste, y_teste)

# %%
# comparando resultados com o classification report
# sem balanceamento
y_pred = lr.predict(x_teste)
print(classification_report(y_teste, y_pred))
# %%
# over
y_pred = imb_pipeline_over.predict(x_teste)
print(classification_report(y_teste, y_pred))
# %%
# under
y_pred = imb_pipeline_under.predict(x_teste)
print(classification_report(y_teste, y_pred))
# %%
# matriz de confusão 
y_pred = imb_pipeline_over.predict(x_teste)
matriz_confusao = confusion_matrix(y_teste, y_pred)
ConfusionMatrixDisplay(matriz_confusao, display_labels=["not churn", "churn"]).plot()

# %%
df_feature_importance  = pd.DataFrame({'Feature': one_hot.get_feature_names_out(x_colunas), 'Coefficient':imb_pipeline_over["logistic_regression"].coef_[0]}) \
.sort_values(by="Coefficient", ascending=False)
df_feature_importance["Feature"] = df_feature_importance["Feature"].str.replace(".*__","",regex=True)
df_feature_importance.sort_values(by="Coefficient", ascending=False)
