import mysql.connector

config_conexao = {
    "host":  "localhost",
    "user": "root",
    "password": "1234",
    "database": "bd_python"
}

try:
    conexao = mysql.connector.connect(**config_conexao)
    if conexao.is_connected():
        print("Conexao com o BD estabelecida")

        cursor = conexao.cursor()
        status = 0

        while status == 0:
             opcao = int(input("Selecione uma opção: \n 1- Inserir \n 2- Editar \n 3- Excluir \n 4- Listar \n 5- Sair"))
             if opcao == 1:
                rm = int(input("Insira o RM do aluno: "))
                nome = input("Insira o nome do aluno: ")
                idade = int(input("Insira a idade do aluno: "))
                curso = input("Insira o curso do aluno: ")

                sql = f"insert into tb_aluno values ({rm},'{nome}', '{idade}', '{curso}');"

                cursor.execute(sql)
                print("Executado com sucesso")


except mysql.connector.Error as erro:
    print(f"Erro ao conectar ao BD: {erro}"),