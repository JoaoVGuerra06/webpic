# webpic: indicadores per capita do SUS

Plataforma web para explorar a produção de procedimentos de urgência e emergência do SUS nas capitais brasileiras. Desenvolvida como projeto de iniciação científica.

**Acesse:** [COLOQUE O LINK DO RENDER]

![Tela do projeto](docs/print.png)

## O problema
Os dados do SUS são públicos, mas difíceis de explorar para quem não programa. A aplicação os transforma em gráficos e mapas comparáveis entre territórios.

## Funcionalidades
- 13 procedimentos
- Gráficos de linhas, barras, barras empilhadas, heatmap e área
- Mapa do Brasil por ano
- Sinalização da qualidade das séries

## Dados e método
- **Fonte:** DATASUS, Sistema de Informações Ambulatoriais (SIA/SUS), por capital e mês.
- **Indicador:** quantidade apresentada ÷ população da capital × 100 mil habitantes.
- **Período:** 2018–2020 e 2023–2024. Os anos de 2021 e 2022 foram excluídos pela descontinuidade observada em parte das séries.

## Limitações
- Um registro não equivale a uma pessoa atendida.
- Ausência de registro não significa ausência de atendimento.
- A população de cada capital é a mesma em todos os anos.
- O mapa colore cada estado com o valor **da sua capital**, não do estado inteiro.

## Como rodar
```bash
pip install -r requirements.txt
python app.py
```
Abra http://127.0.0.1:5000

## Autor
João Vítor F. Guerra. [ORIENTADOR E INSTITUIÇÃO]
