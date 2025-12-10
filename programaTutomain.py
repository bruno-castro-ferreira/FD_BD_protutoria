from conexao_BD import conn


def cadastrar():
    p_matricula = input("Matrícula: ")
    p_nome = input("Nome: ")
    p_disciplina = input("Disciplina: ")

    cursor = conn.cursor()
    
    sql = "INSERT INTO professores (matricula, nome, disciplina) VALUES ( %s, %s, %s)"
    valores = (p_matricula, p_nome, p_disciplina)

    cursor.execute(sql, valores)
    
    conn.commit()
    print(f"SUCESSO! {cursor.rowcount} registro(s) cadastrado(s).")
    cursor.close()

def listar():
    cursor = conn.cursor()
    
    sql = "SELECT * FROM professores"
    cursor.execute(sql)
    
    resultados = cursor.fetchall()
    
    print('\nProfessores encontrados: ')
    for row in resultados:
        print(f"ID: {row[0]}, Matrícula: {row[1]}, Nome: {row[2]}, Disciplina: {row[3]}\n")
    
    cursor.close()

def buscar():
    
    p_matricula = input("Buscar Matrícula: ")
    
    cursor = conn.cursor()
    

    sql = "SELECT id, matricula, nome, disciplina FROM professores WHERE matricula = %s"
    valores = (p_matricula,) 
    
    cursor.execute(sql, valores)
    
    
    resultado = cursor.fetchone()
    
   
    print("--- RESULTADO DA BUSCA ---")
    print(resultado) 
    
    cursor.close()

def deletar():

    p_matricula = input("DELETAR Matrícula: ")
    
    cursor = conn.cursor()
    
    sql = "DELETE FROM professores WHERE matricula = %s"
    valores = (p_matricula,)
    
    cursor.execute(sql, valores)
    
  
    conn.commit()
    
    print(f"SUCESSO! {cursor.rowcount} registro(s) deletado(s).")
    
    cursor.close()


menu = '''

~  Banco de dados da empresa Protutoria  ~

abaixo selecione uma da sopções:
[1] Cadastrar professor.
[2] Listar professores do sistema.
[3] Buscar professor matriculado.
[4] Deletar professor do sistema.
[0] sair.


'''

while True:
    print(menu)
    opcao = int(input('Digite o que vmaos fazer a seguir: '))
    if opcao == 1:
        cadastrar()
    if opcao == 2:
        listar()
    if opcao == 3:
        buscar()
    if opcao == 4:
        deletar()
    if opcao == 0:
        print('\nObrigado por usar nosso programa, até mais !!\n')
        break