#!/bin/bash

echo "🚀 Iniciando projeto de IA de Previsão de Preços"
echo ""

# Verificar se os modelos existem
if [ ! -f "modelo_carros.pkl" ] || [ ! -f "modelo_casas.pkl" ] || [ ! -f "modelo_dolar.pkl" ]; then
    echo "📊 Modelos não encontrados. Treinando todos os modelos..."
    python3 train_all_models.py
    echo ""
fi

echo "🌐 Iniciando servidor web..."
echo "📱 Acesse: http://localhost:5001"
echo ""
python3 app.py

