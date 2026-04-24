# Sistema CRUD de Alunos em Python

Projeto simples de cadastro, listagem e remoção de alunos usando `customtkinter` para uma interface gráfica moderna.

## Visão geral

O sistema permite:
- cadastrar alunos com ID, nome, curso, semestre e nota,
- listar todos os alunos cadastrados,
- remover um aluno por ID.

Os dados são mantidos apenas em memória, ou seja, o projeto não usa banco de dados nem persistência em arquivos.

## Estrutura do projeto

- `main.py` - aplica a interface gráfica e contém as funções de cadastro, listagem e exclusão.
- `aluno.py` - define a classe `Aluno` e o método `para_dicionario()` para conversão em dicionário.

## Dependências

O projeto usa:
- Python 3.10+ (recomendado)
- `customtkinter`

### Instalação da dependência

```bash
python -m pip install customtkinter
```

Se estiver usando um ambiente virtual, ative-o antes da instalação.

## Como executar

No terminal, dentro da pasta do projeto:

```bash
python main.py
```

Em seguida, a janela do sistema será aberta com os campos e os botões de ação.

## Como usar

1. Preencha os campos:
   - `ID Acadêmico`
   - `Nome Completo`
   - `Nome do Curso`
   - `Semestre Atual`
   - `Nota Final`
2. Clique em `Cadastrar Novo` para salvar o aluno na lista.
3. Clique em `Ver Cadastrados` para exibir todos os alunos no painel de texto.
4. Para remover um aluno, informe o `ID Acadêmico` e clique em `Remover (por ID)`.

## Funcionamento interno

- A classe `Aluno` em `aluno.py` representa cada aluno e guarda seus dados.
- `main.py` instancia a classe `SistemaAlunos`, que monta a interface com `customtkinter`.
- Os alunos são armazenados em `self.lista_alunos` como dicionários.
- A listagem é exibida em `CTkTextbox`.
- A remoção faz um filtro da lista pelo `id` informado.

## Possíveis melhorias

- adicionar validação de campos obrigatórios e tipos (por exemplo, nota como número),
- salvar os dados em um arquivo CSV ou JSON para persistência entre execuções,
- implementar edição de aluno,
- melhorar feedback visual ao usuário,
- tratar IDs duplicados para evitar registros com o mesmo identificador.

## Observações

- O sistema atual é um protótipo educativo para demonstrar um CRUD básico com interface gráfica.
- Todos os dados são temporários e desaparecem ao fechar o aplicativo.
