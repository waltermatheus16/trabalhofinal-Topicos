# 🤖 IA de Previsão de Preços - Carros, Casas e Dólar

Projeto completo de Machine Learning para prever preços de **carros**, **casas** e **dólar** com interface web moderna e responsiva.

## ✨ Funcionalidades

- ✅ **3 tipos de previsão**: Carros, Casas e Dólar
- ✅ Interface web moderna com sistema de abas
- ✅ Previsão de preços em tempo real
- ✅ Modelos treinados com Random Forest Regressor
- ✅ API REST para integração
- ✅ Datasets sintéticos gerados automaticamente
- ✅ Design moderno com animações e responsivo

## 🚀 Como usar

### Opção 1: Script automático (Recomendado)

```bash
./run.sh
```

### Opção 2: Passo a passo

#### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

#### 2. Treinar os modelos

```bash
python train_all_models.py
```

Isso irá:
- Gerar datasets sintéticos (5000 carros, 5000 casas, 1000 registros de dólar)
- Treinar 3 modelos de Machine Learning (Random Forest)
- Salvar todos os modelos e encoders
- Mostrar métricas de performance para cada modelo (MAE, R²)

#### 3. Executar o servidor

```bash
python app.py
```

#### 4. Acessar no navegador

Abra: `http://localhost:5001`

## 🎯 Entradas dos Modelos

### 🚗 Carros
- **Ano**: Ano de fabricação (2010-2024)
- **KM**: Quilometragem rodada (0-500.000 km)
- **Marca**: Marca do veículo
- **Modelo**: Modelo do veículo
- **Motor**: Tamanho do motor em litros

### 🏡 Casas
- **Tamanho**: Área em m² (40-500 m²)
- **Quartos**: Número de quartos (1-6)
- **Localização**: Cidade
- **Idade**: Idade do imóvel em anos (0-50)

### 💵 Dólar
- **Preço Histórico**: Último preço em R$
- **Variação 7 dias**: Variação percentual dos últimos 7 dias
- **Volume**: Volume de negociação
- **Selic**: Taxa Selic (%)
- **Inflação**: Taxa de inflação (%)

## 📊 Saída

- **Preço estimado**: Valor previsto formatado em R$

## 🔧 Tecnologias

- **Backend**: Flask (Python)
- **ML**: Random Forest Regressor (scikit-learn)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Processamento**: pandas, numpy
- **Persistência**: joblib

## 📁 Estrutura do Projeto

```
ia fraudes/
├── app.py                 # Servidor Flask e API
├── train_all_models.py    # Script de treinamento (3 modelos)
├── train_model.py         # Script antigo (apenas carros)
├── requirements.txt       # Dependências Python
├── README.md             # Este arquivo
├── run.sh                # Script de inicialização rápida
├── templates/
│   └── index.html        # Interface web
├── static/
│   ├── style.css         # Estilos modernos
│   └── script.js         # Lógica frontend
└── .gitignore            # Arquivos ignorados pelo Git
```

## 🧪 Exemplo de Uso da API

```python
import requests

data = {
    "ano": 2020,
    "km": 40000,
    "marca": "Toyota",
    "modelo": "Corolla",
    "motor": 2.0
}

response = requests.post("http://localhost:5001/api/predict/carros", json=data)
result = response.json()
print(f"Preço estimado: {result['preco_formatado']}")
```

## 📈 Métricas do Modelo

Após o treinamento, você verá:
- **MAE (Mean Absolute Error)**: Erro médio absoluto em R$
- **R² Score**: Coeficiente de determinação (0-1, quanto maior melhor)
- **Erro percentual**: Erro médio em porcentagem

## 🎨 Características do Frontend

- Design moderno com gradientes
- Animações suaves
- Responsivo (mobile-friendly)
- Validação em tempo real
- Feedback visual de loading
- Tratamento de erros

## 🔄 Próximos Passos

Para adaptar para outros tipos de previsão (casas, dólar, gasolina):
1. Modifique `train_model.py` para gerar dados apropriados
2. Ajuste as entradas no formulário HTML
3. Atualize a lógica de predição no backend

## 📝 Notas

- O dataset é gerado sinteticamente para demonstração
- Para produção, use dados reais de mercado
- O modelo pode ser melhorado com mais dados e features

