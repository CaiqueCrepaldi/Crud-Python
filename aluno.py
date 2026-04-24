class Aluno:
    def __init__(self, id_aluno, nome, curso, semestre, nota):
        # Aqui eu defino o que todo aluno precisa ter no sistema
        self.id = id_aluno
        self.nome = nome
        self.curso = curso
        self.semestre = semestre
        self.nota = nota

    def para_dicionario(self):
        # Transformo o objeto em dict pra facilitar a vida na hora de listar ou salvar
        return {
            "id": self.id,
            "nome": self.nome,
            "curso": self.curso,
            "semestre": self.semestre,
            "nota": self.nota
        }