import customtkinter as ctk
from tkinter import messagebox
from aluno import Aluno

# Deixando o visual dark pra não cansar a vista
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SistemaAlunos(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sistema de Alunos - UMC")
        self.geometry("700x500")

        # Minha "tabela" temporária pra guardar a galera
        self.lista_alunos = []
        self.configurar_layout()

    def configurar_layout(self):
        # Criando a barra lateral pra organizar os botões de ação
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")

        self.label_menu = ctk.CTkLabel(self.sidebar, text="OPÇÕES", font=ctk.CTkFont(size=20, weight="bold"))
        self.label_menu.pack(pady=20)

        # Botões do CRUD - cada um chama uma função específica lá embaixo
        self.btn_cadastrar = ctk.CTkButton(self.sidebar, text="Cadastrar Novo", command=self.funcao_cadastrar)
        self.btn_cadastrar.pack(pady=10, padx=20)

        self.btn_listar = ctk.CTkButton(self.sidebar, text="Ver Cadastrados", command=self.funcao_listar)
        self.btn_listar.pack(pady=10, padx=20)

        self.btn_deletar = ctk.CTkButton(self.sidebar, text="Remover (por ID)", fg_color="red", command=self.funcao_deletar)
        self.btn_deletar.pack(pady=10, padx=20)

        # Área da direita onde o usuário digita as informações
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        # Inputs que batem com os 5 campos da classe Aluno
        self.entry_id = ctk.CTkEntry(self.main_frame, placeholder_text="ID Acadêmico")
        self.entry_id.pack(pady=5)
        self.entry_nome = ctk.CTkEntry(self.main_frame, placeholder_text="Nome Completo")
        self.entry_nome.pack(pady=5)
        self.entry_curso = ctk.CTkEntry(self.main_frame, placeholder_text="Nome do Curso")
        self.entry_curso.pack(pady=5)
        self.entry_semestre = ctk.CTkEntry(self.main_frame, placeholder_text="Semestre Atual")
        self.entry_semestre.pack(pady=5)
        self.entry_nota = ctk.CTkEntry(self.main_frame, placeholder_text="Nota Final")
        self.entry_nota.pack(pady=5)

        # Onde o resultado da listagem vai aparecer pro usuário ler
        self.txt_output = ctk.CTkTextbox(self.main_frame, width=400, height=150)
        self.txt_output.pack(pady=10)

    def funcao_cadastrar(self):
        try:
            # Pego o que foi digitado e crio uma instância da classe Aluno
            novo_aluno = Aluno(
                self.entry_id.get(),
                self.entry_nome.get(),
                self.entry_curso.get(),
                self.entry_semestre.get(),
                self.entry_nota.get()
            )
            self.lista_alunos.append(novo_aluno.para_dicionario())
            messagebox.showinfo("Sucesso", "O aluno foi salvo na lista!")
            self.limpar_campos()
        except:
            messagebox.showerror("Erro", "Algo deu errado no cadastro. Verifique os campos.")

    def funcao_listar(self):
        # Limpo a tela antes de mostrar a lista atualizada pra não encavalar
        self.txt_output.delete("0.0", "end")
        texto = ""
        for a in self.lista_alunos:
            texto += f"ID: {a['id']} | {a['nome']} | {a['curso']} | Semestre: {a['semestre']} | Nota: {a['nota']}\n"
        
        self.txt_output.insert("0.0", texto if texto else "A lista está vazia por enquanto.")

    def funcao_deletar(self):
        # Filtro a lista: só fica quem tem o ID diferente do que eu quero apagar
        id_alvo = self.entry_id.get()
        if not id_alvo:
            messagebox.showwarning("Atenção", "Digite um ID no campo acima para excluir.")
            return

        self.lista_alunos = [a for a in self.lista_alunos if a['id'] != id_alvo]
        messagebox.showinfo("Aviso", f"Se o ID {id_alvo} existia, agora foi removido.")
        self.funcao_listar()

    def limpar_campos(self):
        # Só pra não ter que ficar apagando um por um no teclado toda hora
        for campo in [self.entry_id, self.entry_nome, self.entry_curso, self.entry_semestre, self.entry_nota]:
            campo.delete(0, 'end')

if __name__ == "__main__":
    app = SistemaAlunos()
    app.mainloop()