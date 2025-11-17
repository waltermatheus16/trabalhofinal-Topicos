import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
import json
from datetime import datetime, timedelta

np.random.seed(42)

print("=" * 60)
print("🚀 TREINANDO MODELOS DE IA PARA PREVISÃO DE PREÇOS")
print("=" * 60)

# ============================================================================
# 1. MODELO DE PREVISÃO DE PREÇOS DE CARROS
# ============================================================================
print("\n" + "=" * 60)
print("🚗 1. TREINANDO MODELO DE PREVISÃO DE PREÇOS DE CARROS")
print("=" * 60)

marcas = ['Toyota', 'Ford', 'Volkswagen', 'Chevrolet', 'Fiat', 'Honda', 'Hyundai', 'Nissan']
modelos = {
    'Toyota': ['Corolla', 'Hilux', 'SW4', 'Yaris'],
    'Ford': ['Fiesta', 'Focus', 'Ranger', 'EcoSport'],
    'Volkswagen': ['Golf', 'Polo', 'Amarok', 'T-Cross'],
    'Chevrolet': ['Onix', 'Cruze', 'S10', 'Tracker'],
    'Fiat': ['Uno', 'Palio', 'Toro', 'Strada'],
    'Honda': ['Civic', 'Fit', 'HR-V', 'CR-V'],
    'Hyundai': ['HB20', 'Creta', 'Tucson', 'i30'],
    'Nissan': ['March', 'Versa', 'Kicks', 'Frontier']
}

dados_carros = []
for _ in range(5000):
    marca = np.random.choice(marcas)
    modelo = np.random.choice(modelos[marca])
    ano = np.random.randint(2010, 2024)
    km = np.random.randint(0, 200000)
    motor = np.random.choice([1.0, 1.4, 1.6, 1.8, 2.0, 2.4, 3.0])
    
    preco_base = 30000
    preco = preco_base
    preco += (ano - 2010) * 5000
    preco -= (km / 1000) * 200
    preco += (motor - 1.0) * 15000
    
    ajuste_marca = {
        'Toyota': 10000, 'Honda': 8000, 'Volkswagen': 7000,
        'Ford': 5000, 'Chevrolet': 4000, 'Hyundai': 3000,
        'Nissan': 3000, 'Fiat': 2000
    }
    preco += ajuste_marca[marca]
    preco += np.random.normal(0, 5000)
    preco = max(15000, preco)
    
    dados_carros.append({
        'ano': ano,
        'km': km,
        'marca': marca,
        'modelo': modelo,
        'motor': motor,
        'preco': round(preco, 2)
    })

df_carros = pd.DataFrame(dados_carros)
df_carros.to_csv('carros.csv', index=False)
print(f"✅ Dataset de carros criado: {len(df_carros)} registros")

le_marca = LabelEncoder()
le_modelo = LabelEncoder()
df_carros["marca_encoded"] = le_marca.fit_transform(df_carros["marca"])
df_carros["modelo_encoded"] = le_modelo.fit_transform(df_carros["modelo"])

X_carros = df_carros[["ano", "km", "marca_encoded", "modelo_encoded", "motor"]]
y_carros = df_carros["preco"]

X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(X_carros, y_carros, test_size=0.2, random_state=42)
modelo_carros = RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1)
modelo_carros.fit(X_train_c, y_train_c)

pred_c = modelo_carros.predict(X_test_c)
mae_c = mean_absolute_error(y_test_c, pred_c)
r2_c = r2_score(y_test_c, pred_c)

print(f"📊 Métricas: MAE = R$ {mae_c:.2f}, R² = {r2_c:.4f}")

joblib.dump(modelo_carros, "modelo_carros.pkl")
joblib.dump(le_marca, "label_marca.pkl")
joblib.dump(le_modelo, "label_modelo.pkl")

modelo_mapping = {}
for marca in marcas:
    for mod in modelos[marca]:
        marca_idx = int(le_marca.transform([marca])[0])
        modelo_idx = int(le_modelo.transform([mod])[0])
        modelo_mapping[f"{marca}_{mod}"] = {"marca": marca_idx, "modelo": modelo_idx}

with open('modelo_mapping.json', 'w') as f:
    json.dump(modelo_mapping, f, indent=2)

print("✅ Modelo de carros salvo!")

# ============================================================================
# 2. MODELO DE PREVISÃO DE PREÇOS DE CASAS
# ============================================================================
print("\n" + "=" * 60)
print("🏡 2. TREINANDO MODELO DE PREVISÃO DE PREÇOS DE CASAS")
print("=" * 60)

localizacoes = ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Curitiba', 'Porto Alegre', 
                'Brasília', 'Salvador', 'Recife', 'Fortaleza', 'Florianópolis']

dados_casas = []
for _ in range(5000):
    tamanho = np.random.uniform(40, 300)  # m²
    quartos = np.random.randint(1, 6)
    localizacao = np.random.choice(localizacoes)
    idade = np.random.randint(0, 50)  # anos
    
    # Calcular preço baseado nas características
    preco_base = 200000
    
    # Ajuste por tamanho (R$ por m² varia por localização)
    preco_por_m2 = {
        'São Paulo': 8000, 'Rio de Janeiro': 7500, 'Brasília': 6000,
        'Belo Horizonte': 5000, 'Curitiba': 5500, 'Porto Alegre': 5000,
        'Salvador': 4000, 'Recife': 4000, 'Fortaleza': 3500, 'Florianópolis': 6000
    }
    
    preco = tamanho * preco_por_m2[localizacao]
    
    # Ajuste por quartos
    preco += quartos * 50000
    
    # Ajuste por idade (casas mais novas valem mais)
    preco -= idade * 3000
    
    # Adicionar ruído
    preco += np.random.normal(0, preco * 0.1)
    preco = max(150000, preco)
    
    dados_casas.append({
        'tamanho': round(tamanho, 2),
        'quartos': quartos,
        'localizacao': localizacao,
        'idade': idade,
        'preco': round(preco, 2)
    })

df_casas = pd.DataFrame(dados_casas)
df_casas.to_csv('casas.csv', index=False)
print(f"✅ Dataset de casas criado: {len(df_casas)} registros")

le_localizacao = LabelEncoder()
df_casas["localizacao_encoded"] = le_localizacao.fit_transform(df_casas["localizacao"])

X_casas = df_casas[["tamanho", "quartos", "localizacao_encoded", "idade"]]
y_casas = df_casas["preco"]

X_train_h, X_test_h, y_train_h, y_test_h = train_test_split(X_casas, y_casas, test_size=0.2, random_state=42)
modelo_casas = RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1)
modelo_casas.fit(X_train_h, y_train_h)

pred_h = modelo_casas.predict(X_test_h)
mae_h = mean_absolute_error(y_test_h, pred_h)
r2_h = r2_score(y_test_h, pred_h)

print(f"📊 Métricas: MAE = R$ {mae_h:.2f}, R² = {r2_h:.4f}")

joblib.dump(modelo_casas, "modelo_casas.pkl")
joblib.dump(le_localizacao, "label_localizacao.pkl")

print("✅ Modelo de casas salvo!")

# ============================================================================
# 3. MODELO DE PREVISÃO DO DÓLAR
# ============================================================================
print("\n" + "=" * 60)
print("💵 3. TREINANDO MODELO DE PREVISÃO DO DÓLAR")
print("=" * 60)

# Simular dados históricos do dólar
data_inicial = datetime(2020, 1, 1)
dados_dolar = []
preco_atual = 5.20  # Preço inicial em R$

for i in range(1000):  # 1000 dias de histórico
    data = data_inicial + timedelta(days=i)
    
    # Variação diária (simulando volatilidade)
    variacao_diaria = np.random.normal(0, 0.05)
    preco_atual = preco_atual * (1 + variacao_diaria)
    preco_atual = max(4.0, min(6.5, preco_atual))  # Limitar entre 4.0 e 6.5
    
    # Calcular variação dos últimos 7 dias
    if i >= 7:
        variacao_7d = (preco_atual - dados_dolar[i-7]['preco_historico']) / dados_dolar[i-7]['preco_historico'] * 100
    else:
        variacao_7d = 0
    
    # Volume (simulado)
    volume = np.random.uniform(1000000, 5000000)
    
    # Indicadores econômicos básicos (simulados)
    selic = np.random.uniform(10, 14)  # Taxa Selic
    inflacao = np.random.uniform(3, 8)  # Inflação
    
    dados_dolar.append({
        'data': data.strftime('%Y-%m-%d'),
        'preco_historico': round(preco_atual, 4),
        'variacao_7d': round(variacao_7d, 2),
        'volume': round(volume, 2),
        'selic': round(selic, 2),
        'inflacao': round(inflacao, 2),
        'preco_futuro': round(preco_atual * (1 + np.random.normal(0, 0.02)), 4)  # Preço no próximo dia
    })

df_dolar = pd.DataFrame(dados_dolar)
df_dolar.to_csv('dolar.csv', index=False)
print(f"✅ Dataset de dólar criado: {len(df_dolar)} registros")

# Usar últimas 7 features para prever o próximo preço
X_dolar = df_dolar[["preco_historico", "variacao_7d", "volume", "selic", "inflacao"]]
y_dolar = df_dolar["preco_futuro"]

X_train_d, X_test_d, y_train_d, y_test_d = train_test_split(X_dolar, y_dolar, test_size=0.2, random_state=42)
modelo_dolar = RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1)
modelo_dolar.fit(X_train_d, y_train_d)

pred_d = modelo_dolar.predict(X_test_d)
mae_d = mean_absolute_error(y_test_d, pred_d)
r2_d = r2_score(y_test_d, pred_d)

print(f"📊 Métricas: MAE = R$ {mae_d:.4f}, R² = {r2_d:.4f}")

joblib.dump(modelo_dolar, "modelo_dolar.pkl")

print("✅ Modelo de dólar salvo!")

# ============================================================================
# RESUMO FINAL
# ============================================================================
print("\n" + "=" * 60)
print("✅ TODOS OS MODELOS TREINADOS COM SUCESSO!")
print("=" * 60)
print("\n📊 Resumo dos Modelos:")
print(f"   🚗 Carros:   MAE = R$ {mae_c:.2f}, R² = {r2_c:.4f}")
print(f"   🏡 Casas:    MAE = R$ {mae_h:.2f}, R² = {r2_h:.4f}")
print(f"   💵 Dólar:    MAE = R$ {mae_d:.4f}, R² = {r2_d:.4f}")
print("\n🎯 Próximo passo: Execute 'python app.py' para iniciar o servidor web")

