create database protutoria;
use protutoria;
create table professores (
    id INT PRIMARY KEY NOT NULL,
    matricula VARCHAR(50) NOT NULL,
    nome VARCHAR(100) NOT NULL,
    disciplina VARCHAR(100) NOT NULL
);


ALTER TABLE professores 
MODIFY id INT NOT NULL AUTO_INCREMENT;
