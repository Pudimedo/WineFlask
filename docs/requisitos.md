Requisitos Funcionais (RF)
1. Cadastro de Usuário

RF1.1: O sistema deve permitir que um usuário se cadastre fornecendo nome, email e senha.

RF1.2: O sistema deve validar se o email informado já está cadastrado e impedir duplicidade.

RF1.3: Após cadastro bem-sucedido, o usuário deve receber uma mensagem de confirmação.

RF1.4: O cadastro deve criar um registro persistente no banco de dados SQLite.

2. Login e Logout

RF2.1: O sistema deve permitir que o usuário faça login usando email e senha cadastrados.

RF2.2: Se o email ou senha estiverem incorretos, o sistema deve exibir uma mensagem de erro.

RF2.3: Após login bem-sucedido, o usuário deve ser redirecionado para a página inicial.

RF2.4: O usuário deve poder fazer logout, encerrando a sessão atual e retornando à página inicial.

3. Listagem de Produtos

RF3.1: O sistema deve exibir uma lista de produtos com nome, preço e descrição.

RF3.2: O usuário deve poder visualizar todos os produtos disponíveis na loja.

RF3.3: A listagem de produtos deve ser persistente no banco de dados.

4. Carrinho de Compras

RF4.1: O sistema deve permitir que um usuário autenticado adicione produtos ao carrinho.

RF4.2: O carrinho deve ser individual para cada usuário e armazenado na sessão.

RF4.3: O sistema deve permitir que o usuário visualize os produtos no carrinho com o total do valor.

RF4.4: O usuário deve poder remover produtos do carrinho.

RF4.5: O sistema deve atualizar a sessão do carrinho sempre que produtos forem adicionados ou removidos.

5. Mensagens de Feedback

RF5.1: O sistema deve exibir mensagens para o usuário em casos de sucesso, erro ou informação, como:

Cadastro realizado com sucesso.

Email já cadastrado.

Produto adicionado ou removido do carrinho.

Login ou senha incorretos.

6. Inicialização e Persistência

RF6.1: O sistema deve criar as tabelas do banco de dados automaticamente ao iniciar se não existirem.

RF6.2: O sistema deve inserir produtos fixos no banco de dados na primeira execução, caso não existam registros.