#Criando um CRUD
import mysql.connector
#conexão com banco de dados
conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="servidor_crud_python"
)
cursor = conexao.cursor()
#produtos
produtos = [{'nome':'Doritos', 'valor':10.50}, {'nome':'Cheetos', 'valor':12.00}, {'nome':'Fandangos', 'valor':11.00}, {'nome':'Ruffles', 'valor':9.80}, {'nome':'Sensações', 'valor':14.15}]
#CREATE
def inserirProduto(nome, valor):
   comando = f'INSERT INTO vendas (nome_produto, valor_produto) VALUES ("{nome}", "{valor}")'
   cursor.execute(comando)  #edita o banco de dados
   conexao.commit()


for produto in produtos:
    inserirProduto(produto['nome'], produto['valor']) #adicionando todos os produtos dentro do array


#READ
comando = 'SELECT * FROM vendas'
cursor.execute(comando)
resultado = cursor.fetchall() #busca os dados do banco de dados
print(resultado) #imprimindo os resultados

#UPDATE
def atualizarProduto(id, nome, valor):
    comando = f'UPDATE vendas SET nome_produto = "{nome}", valor_produto = "{valor}" WHERE id_vendas = {id}'
    cursor.execute(comando)
    conexao.commit()

atualizarProduto(1, 'Doritos', 12.99) #atualizando o valor do doritos de 10.50 para 12.99

#DELETE
def deletarProduto(id):
    comando = f'DELETE FROM vendas WHERE id_vendas = {id}'
    cursor.execute(comando)
    conexao.commit()

deletarProduto(4) #deletando o ruffles
resultado = cursor.fetchall() #busca os dados do banco de dados

#fechando a conexão e o cursor
cursor.close()
conexao.close()