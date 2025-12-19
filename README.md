# Dashboard de Análise de Desempenho Escolar

Este projeto foi desenvolvido como atividade acadêmica com o objetivo de
analisar o desempenho de alunos em diferentes disciplinas, utilizando Python
e a biblioteca Streamlit para visualização dos dados.

## Tecnologias utilizadas
- Python 3
- Streamlit
- Pandas
- Matplotlib
- Seaborn
- Plotly

## Como executar o projeto

1. Abra o terminal na pasta do projeto  
2. Acesse a pasta do aplicativo:

cd app

3. Instale as dependências necessárias:

pip install streamlit pandas matplotlib seaborn plotly

4. Execute o dashboard:

streamlit run app.py

5. Após executar o comando, o Streamlit irá abrir automaticamente no navegador.
Caso não abra, acesse:

http://localhost:8501

## Descrição do funcionamento

O dashboard apresenta inicialmente métricas gerais, como a quantidade total
de alunos e a média das notas em matemática, leitura e escrita.

Em seguida, são exibidos gráficos que comparam o desempenho dos alunos de
acordo com diferentes categorias, como:

- Gênero
- Curso preparatório
- Tipo de almoço
- Grupo étnico
- Nível educacional dos pais

Por fim, são apresentados histogramas interativos que mostram a distribuição
das notas em cada disciplina.

## Considerações finais

Este projeto teve como finalidade aplicar conceitos de análise de dados e
visualização estudados ao longo do curso, utilizando bibliotecas populares
do ecossistema Python.