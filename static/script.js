// Dados de modelos por marca
const modelosPorMarca = {
    'Toyota': ['Corolla', 'Hilux', 'SW4', 'Yaris'],
    'Ford': ['Fiesta', 'Focus', 'Ranger', 'EcoSport'],
    'Volkswagen': ['Golf', 'Polo', 'Amarok', 'T-Cross'],
    'Chevrolet': ['Onix', 'Cruze', 'S10', 'Tracker'],
    'Fiat': ['Uno', 'Palio', 'Toro', 'Strada'],
    'Honda': ['Civic', 'Fit', 'HR-V', 'CR-V'],
    'Hyundai': ['HB20', 'Creta', 'Tucson', 'i30'],
    'Nissan': ['March', 'Versa', 'Kicks', 'Frontier']
};

// Elementos do DOM
const tabButtons = document.querySelectorAll('.tab-btn');
const tabContents = document.querySelectorAll('.tab-content');
const formCarros = document.getElementById('formCarros');
const formCasas = document.getElementById('formCasas');
const formDolar = document.getElementById('formDolar');
const marcaSelect = document.getElementById('marca');
const modeloSelect = document.getElementById('modelo');
const resultContainer = document.getElementById('result');
const errorContainer = document.getElementById('error');
const priceDisplay = document.getElementById('priceDisplay');
const errorMessage = document.getElementById('errorMessage');

// Sistema de abas
tabButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        const targetTab = btn.getAttribute('data-tab');
        
        // Remover active de todos
        tabButtons.forEach(b => b.classList.remove('active'));
        tabContents.forEach(c => c.classList.remove('active'));
        
        // Adicionar active no selecionado
        btn.classList.add('active');
        document.getElementById(`tab-${targetTab}`).classList.add('active');
        
        // Esconder resultados anteriores
        resultContainer.style.display = 'none';
        errorContainer.style.display = 'none';
    });
});

// Atualizar modelos quando a marca mudar (CARROS)
if (marcaSelect) {
    marcaSelect.addEventListener('change', function() {
        const marca = this.value;
        modeloSelect.innerHTML = '<option value="">Selecione um modelo</option>';
        
        if (marca && modelosPorMarca[marca]) {
            modeloSelect.disabled = false;
            modelosPorMarca[marca].forEach(modelo => {
                const option = document.createElement('option');
                option.value = modelo;
                option.textContent = modelo;
                modeloSelect.appendChild(option);
            });
        } else {
            modeloSelect.disabled = true;
        }
    });
}

// Função auxiliar para mostrar loading
function setLoading(form, isLoading) {
    const btn = form.querySelector('.btn-predict');
    const btnText = form.querySelector('.btn-text');
    const btnLoading = form.querySelector('.btn-loading');
    
    if (isLoading) {
        btn.disabled = true;
        btnText.style.display = 'none';
        btnLoading.style.display = 'inline';
    } else {
        btn.disabled = false;
        btnText.style.display = 'inline';
        btnLoading.style.display = 'none';
    }
}

// Função auxiliar para mostrar resultado
function showResult(precoFormatado) {
    resultContainer.style.display = 'none';
    errorContainer.style.display = 'none';
    
    priceDisplay.textContent = precoFormatado;
    resultContainer.style.display = 'block';
    resultContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Função auxiliar para mostrar erro
function showError(message) {
    resultContainer.style.display = 'none';
    errorContainer.style.display = 'none';
    
    errorMessage.textContent = message;
    errorContainer.style.display = 'block';
    errorContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Formulário de CARROS
if (formCarros) {
    formCarros.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        setLoading(formCarros, true);
        resultContainer.style.display = 'none';
        errorContainer.style.display = 'none';
        
        const formData = {
            ano: parseInt(document.getElementById('ano').value),
            km: parseInt(document.getElementById('km').value),
            marca: document.getElementById('marca').value,
            modelo: document.getElementById('modelo').value,
            motor: parseFloat(document.getElementById('motor').value)
        };
        
        try {
            const response = await fetch('/api/predict/carros', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData)
            });
            
            const data = await response.json();
            
            if (!response.ok) {
                throw new Error(data.error || 'Erro ao fazer predição');
            }
            
            showResult(data.preco_formatado);
        } catch (error) {
            showError(error.message);
        } finally {
            setLoading(formCarros, false);
        }
    });
}

// Formulário de CASAS
if (formCasas) {
    formCasas.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        setLoading(formCasas, true);
        resultContainer.style.display = 'none';
        errorContainer.style.display = 'none';
        
        const formData = {
            tamanho: parseFloat(document.getElementById('tamanho').value),
            quartos: parseInt(document.getElementById('quartos').value),
            localizacao: document.getElementById('localizacao').value,
            idade: parseInt(document.getElementById('idade').value)
        };
        
        try {
            const response = await fetch('/api/predict/casas', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData)
            });
            
            const data = await response.json();
            
            if (!response.ok) {
                throw new Error(data.error || 'Erro ao fazer predição');
            }
            
            showResult(data.preco_formatado);
        } catch (error) {
            showError(error.message);
        } finally {
            setLoading(formCasas, false);
        }
    });
}

// Formulário de DÓLAR
if (formDolar) {
    formDolar.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        setLoading(formDolar, true);
        resultContainer.style.display = 'none';
        errorContainer.style.display = 'none';
        
        const formData = {
            preco_historico: parseFloat(document.getElementById('preco_historico').value),
            variacao_7d: parseFloat(document.getElementById('variacao_7d').value),
            volume: parseFloat(document.getElementById('volume').value),
            selic: parseFloat(document.getElementById('selic').value),
            inflacao: parseFloat(document.getElementById('inflacao').value)
        };
        
        try {
            const response = await fetch('/api/predict/dolar', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(formData)
            });
            
            const data = await response.json();
            
            if (!response.ok) {
                throw new Error(data.error || 'Erro ao fazer predição');
            }
            
            showResult(data.preco_formatado);
        } catch (error) {
            showError(error.message);
        } finally {
            setLoading(formDolar, false);
        }
    });
}

// Validação em tempo real
document.querySelectorAll('input, select').forEach(input => {
    input.addEventListener('input', function() {
        if (this.checkValidity()) {
            this.style.borderColor = 'var(--border-color)';
        } else {
            this.style.borderColor = 'var(--error-color)';
        }
    });
});
