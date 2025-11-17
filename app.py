from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
import json
import os

app = Flask(__name__)

# Carregar todos os modelos
def load_models():
    modelos = {}
    
    # Modelo de carros
    if os.path.exists('modelo_carros.pkl'):
        modelos['carros'] = {
            'modelo': joblib.load('modelo_carros.pkl'),
            'le_marca': joblib.load('label_marca.pkl'),
            'le_modelo': joblib.load('label_modelo.pkl')
        }
        with open('modelo_mapping.json', 'r') as f:
            modelos['carros']['mapping'] = json.load(f)
    
    # Modelo de casas
    if os.path.exists('modelo_casas.pkl'):
        modelos['casas'] = {
            'modelo': joblib.load('modelo_casas.pkl'),
            'le_localizacao': joblib.load('label_localizacao.pkl')
        }
    
    # Modelo de dólar
    if os.path.exists('modelo_dolar.pkl'):
        modelos['dolar'] = {
            'modelo': joblib.load('modelo_dolar.pkl')
        }
    
    return modelos

modelos = load_models()

# Dados para o frontend
MARCAS = ['Toyota', 'Ford', 'Volkswagen', 'Chevrolet', 'Fiat', 'Honda', 'Hyundai', 'Nissan']
MODELOS = {
    'Toyota': ['Corolla', 'Hilux', 'SW4', 'Yaris'],
    'Ford': ['Fiesta', 'Focus', 'Ranger', 'EcoSport'],
    'Volkswagen': ['Golf', 'Polo', 'Amarok', 'T-Cross'],
    'Chevrolet': ['Onix', 'Cruze', 'S10', 'Tracker'],
    'Fiat': ['Uno', 'Palio', 'Toro', 'Strada'],
    'Honda': ['Civic', 'Fit', 'HR-V', 'CR-V'],
    'Hyundai': ['HB20', 'Creta', 'Tucson', 'i30'],
    'Nissan': ['March', 'Versa', 'Kicks', 'Frontier']
}

LOCALIZACOES = ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Curitiba', 'Porto Alegre', 
                'Brasília', 'Salvador', 'Recife', 'Fortaleza', 'Florianópolis']

@app.route('/')
def index():
    return render_template('index.html', 
                         marcas=MARCAS, 
                         modelos=MODELOS,
                         localizacoes=LOCALIZACOES)

@app.route('/api/modelos/<marca>')
def get_modelos(marca):
    if marca in MODELOS:
        return jsonify(MODELOS[marca])
    return jsonify([])

@app.route('/api/predict/carros', methods=['POST'])
def predict_carros():
    if 'carros' not in modelos:
        return jsonify({'error': 'Modelo de carros não encontrado. Execute train_all_models.py primeiro.'}), 500
    
    try:
        data = request.json
        ano = int(data['ano'])
        km = int(data['km'])
        marca = data['marca']
        modelo_nome = data['modelo']
        motor = float(data['motor'])
        
        if marca not in MARCAS or modelo_nome not in MODELOS.get(marca, []):
            return jsonify({'error': 'Marca ou modelo inválido'}), 400
        
        marca_encoded = modelos['carros']['le_marca'].transform([marca])[0]
        modelo_encoded = modelos['carros']['le_modelo'].transform([modelo_nome])[0]
        
        novo = pd.DataFrame([{
            'ano': ano,
            'km': km,
            'marca_encoded': marca_encoded,
            'modelo_encoded': modelo_encoded,
            'motor': motor
        }])
        
        preco_estimado = modelos['carros']['modelo'].predict(novo)[0]
        
        return jsonify({
            'preco_estimado': round(preco_estimado, 2),
            'preco_formatado': f'R$ {preco_estimado:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/predict/casas', methods=['POST'])
def predict_casas():
    if 'casas' not in modelos:
        return jsonify({'error': 'Modelo de casas não encontrado. Execute train_all_models.py primeiro.'}), 500
    
    try:
        data = request.json
        tamanho = float(data['tamanho'])
        quartos = int(data['quartos'])
        localizacao = data['localizacao']
        idade = int(data['idade'])
        
        if localizacao not in LOCALIZACOES:
            return jsonify({'error': 'Localização inválida'}), 400
        
        localizacao_encoded = modelos['casas']['le_localizacao'].transform([localizacao])[0]
        
        novo = pd.DataFrame([{
            'tamanho': tamanho,
            'quartos': quartos,
            'localizacao_encoded': localizacao_encoded,
            'idade': idade
        }])
        
        preco_estimado = modelos['casas']['modelo'].predict(novo)[0]
        
        return jsonify({
            'preco_estimado': round(preco_estimado, 2),
            'preco_formatado': f'R$ {preco_estimado:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/predict/dolar', methods=['POST'])
def predict_dolar():
    if 'dolar' not in modelos:
        return jsonify({'error': 'Modelo de dólar não encontrado. Execute train_all_models.py primeiro.'}), 500
    
    try:
        data = request.json
        preco_historico = float(data['preco_historico'])
        variacao_7d = float(data['variacao_7d'])
        volume = float(data['volume'])
        selic = float(data['selic'])
        inflacao = float(data['inflacao'])
        
        novo = pd.DataFrame([{
            'preco_historico': preco_historico,
            'variacao_7d': variacao_7d,
            'volume': volume,
            'selic': selic,
            'inflacao': inflacao
        }])
        
        preco_estimado = modelos['dolar']['modelo'].predict(novo)[0]
        
        return jsonify({
            'preco_estimado': round(preco_estimado, 4),
            'preco_formatado': f'R$ {preco_estimado:.4f}'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    modelos_carregados = list(modelos.keys())
    if not modelos_carregados:
        print("⚠️  AVISO: Nenhum modelo encontrado!")
        print("   Execute 'python train_all_models.py' primeiro para treinar os modelos.")
        print("   Iniciando servidor mesmo assim...")
    else:
        print(f"✅ Modelos carregados: {', '.join(modelos_carregados)}")
    
    print("\n🚀 Servidor iniciado!")
    print("📱 Acesse: http://localhost:5001")
    app.run(debug=True, host='0.0.0.0', port=5001)
