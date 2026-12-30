# Etapa 5: Autenticação com JWT

## 🎯 Objetivo
Hoje qualquer pessoa que abre a API vê e apaga os pets de todo mundo.
Nesta etapa, o tutor vai ter **e-mail e senha**, vai fazer **login** e cada um vai ver só os próprios pets.

## 📚 O que você vai aprender
- **Hash de senha**: guardar a senha de um jeito que nem você consegue ler
- **Autenticação** (quem é você?) e **autorização** (o que você pode fazer?)
- **JWT**: o "crachá" que a API entrega no login e confere em cada pedido
- **Header `Authorization: Bearer ...`**: por onde o crachá é enviado
- **OAuth2PasswordBearer** e `Depends`: proteger rotas no FastAPI
- **Status 401 e 409**: não autenticado e conflito (e-mail já cadastrado)

## ✅ Tarefas (uma de cada vez)

**Parte 1: Senha e cadastro**
- [ ] 5.1 Instalar o `pwdlib` e criar `seguranca.py`, com as funções de gerar o hash e verificar a senha
- [ ] 5.2 Adicionar `email` (único) e `senha_hash` em `tutores`, com uma migration
- [ ] 5.3 Cadastrar o tutor com e-mail e senha no `POST /tutores`, sem nunca devolver a senha nem o hash, e responder **409** se o e-mail já existir

**Parte 2: Login e token**
- [ ] 5.4 Instalar o `PyJWT`, colocar a chave secreta no `.env` e criar a função que gera o token
- [ ] 5.5 Criar a rota `POST /login`, que devolve o token ou responde **401**
- [ ] 5.6 Criar a dependência `get_tutor_atual`, que lê o token e descobre quem é o tutor, e testar com `GET /tutores/me`

**Parte 3: Cada tutor vê só os próprios pets**
- [ ] 5.7 Proteger `POST /pets` e `GET /pets`: o dono vem do token, e não mais do `tutor_id` enviado
- [ ] 5.8 Proteger `GET`, `PUT` e `DELETE /pets/{id}`: pet de outro tutor responde **404**
- [ ] 5.9 Remover o `GET /tutores`, que mostra os dados de todos os tutores
- [ ] 5.10 Testar tudo pelo `/docs` com dois tutores diferentes e conferir os status codes

## 🏁 Como saber que terminou
Sem token, as rotas de pets respondem **401**. Com token, cada tutor vê, edita e remove só os próprios pets.
No banco, a coluna da senha mostra só o hash, e a chave secreta não aparece no GitHub.

## 📝 Minhas anotações
_Escreva aqui o que aprendeu e as dúvidas que surgirem._
