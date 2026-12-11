# Etapa 2: Persistência com SQLite

## 🎯 Objetivo
Fazer o cadastro de pets e tutores **continuar existindo depois que o programa fecha**.
Os dados saem das listas em memória e vão para um banco **SQLite**, usando **SQL puro** (sem ORM).

## 📚 O que você vai aprender
- O que é um **banco de dados relacional**: tabelas, linhas e colunas
- Usar o módulo `sqlite3`, que já vem com o Python (não precisa instalar nada)
- Comandos SQL: `CREATE TABLE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`
- **Chave primária** (`id`) e **chave estrangeira** (o pet aponta para o tutor)
- **JOIN**: juntar duas tabelas numa consulta só
- **Consultas parametrizadas** (`?`): o jeito seguro de colocar valores no SQL, que evita *SQL injection*
- `commit` e transações: quando o banco grava de verdade

## ✅ Tarefas (uma de cada vez)
- [ ] 2.1 Criar o banco e as tabelas `tutores` e `pets`
- [ ] 2.2 **C**reate: cadastrar tutor no banco (`INSERT`)
- [ ] 2.3 **R**ead: listar tutores do banco (`SELECT`)
- [ ] 2.4 **C**reate: cadastrar pet no banco, ligado a um tutor
- [ ] 2.5 **R**ead: listar pets com o nome do tutor (`SELECT` com `JOIN`)
- [ ] 2.6 **U**pdate: editar pet no banco (`UPDATE`)
- [ ] 2.7 **D**elete: remover pet do banco (`DELETE`)
- [ ] 2.8 Apagar as listas em memória e testar tudo fechando e abrindo o programa

## 🏁 Como saber que terminou
Você cadastra tutores e pets, **fecha o programa, abre de novo e eles continuam lá**.
Editar e remover também ficam salvos, e nada trava quando alguém digita algo errado.

## 📝 Minhas anotações
_Escreva aqui o que aprendeu e as dúvidas que surgirem._
