# PyTorch: início rápido

Use este guia para executar os exercícios da semana 1 e o experimento de
regressão linear. Os comandos abaixo devem ser executados a partir da raiz
do repositório.

## Objetivo da semana 1

Entender e explicar o fluxo: dados → forward → loss → backward → optimizer →
validação → checkpoint → inferência.

## Requisitos

- Python 3.13
- PyTorch e NumPy, nas versões registradas em `requirements.txt`

## Preparar o ambiente

Crie o ambiente virtual usando Python 3.13:

```console
py -3.13 -m venv .venv
```

Ative o ambiente no terminal escolhido:

**Prompt de Comando (CMD):**

```cmd
.venv\Scripts\activate.bat
```

**PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

Ambientes corporativos podem bloquear `Activate.ps1` pela política de execução;
nesse caso, use o Prompt de Comando.

Confirme que o ambiente ativo usa Python 3.13 e instale as dependências:

```console
python --version
python -m pip install -r requirements.txt
```

## Executar os exercícios

Execute os scripts na ordem recomendada:

```console
python exercises\week-01\00-pytorch-intro.py
python exercises\week-01\01-tensor-basics.py
python exercises\week-01\02-autograd-basics.py
python exercises\week-01\03-learning-basics.py
python exercises\week-01\04-linear-basics.py
```

Cada script apresenta um conceito e termina com sugestões para praticar.
Em especial, observe como `backward()` calcula gradientes no exercício de
autograd e como esses gradientes são usados no loop de treinamento.

## Treinar e usar o experimento

Continue na raiz do repositório — os caminhos dos checkpoints são relativos a
ela:

```console
python experiments\linear-regression\train.py
python experiments\linear-regression\inference.py
```

O treino salva `model_epoch_1000.pth` e `training_metadata.txt` em
`experiments/linear-regression/checkpoints/`. A inferência carrega o checkpoint
gerado pelo treino. Os arquivos de modelo (`.pth`) são ignorados pelo Git.

## Praticar uma variação

Em `experiments/linear-regression/train.py`, os dados atuais representam
`y = 5x`. Mantenha `x_train` como está e altere `y_train` para representar
`y = 3x + 2`:

```python
y_train = torch.tensor([
    [5.0],
    [8.0],
    [11.0],
    [14.0],
    [17.0],
], dtype=torch.float32)
```

Treine novamente e compare os parâmetros aprendidos com `w = 3` e `b = 2`.
Para comparar as previsões com os valores corretos, atualize também os valores
esperados de validação em `train.py` e de inferência em `inference.py`, pois
eles ainda representam `y = 5x`.
Para observar o efeito da taxa de aprendizagem, altere `learning_rate` em
`03-learning-basics.py` ou o parâmetro `lr` do otimizador em `train.py`.

## Se algo falhar

- Se aparecer `ModuleNotFoundError` para `torch` ou `numpy`, instale as
  dependências no ambiente Python ativo com o comando da seção de preparação.
- Se a inferência não encontrar o checkpoint, execute o treino primeiro.
- Se os scripts não encontrarem os caminhos de saída, confirme que o terminal
  está na raiz do repositório.
