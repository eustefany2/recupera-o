import sqlite3 as sql
import flet as ft

def main (page:ft.Page):
    page.title = "Sistema de Cadastro"
    def click(e):
        banco = sql.connect('cadastro.db')
        cursor = banco.cursor()
        cursor.execute("CREATE TABLE if not exists cadastro (nome TEXT, email TEXT, cpf integer, telefone integer)")
        #cursor.execute ("INSERT INTO cadastro VALUES('Amanda','amanda05@gmail.com',15751572,99596478)")
        #cursor.execute ("INSERT INTO cadastro VALUES('Bruno','Bruninho215@gmail.com',3496725547,9357941)")
        #cursor.execute ("INSERT INTO cadastro VALUES('carla','carla77@gmail.com',6656619725,934844545)")
        #cursor.execute ("INSERT INTO cadastro VALUES('danilo','danilo7@gmail.com',6656658425,9372644545)")
        banco.commit()
        if nome.value == "":
            page.open(ft.SnackBar(ft.Text("ta errado põe o nome jumento",color="white"),bgcolor="red"))
        elif email.value == "":
            page.open(ft.SnackBar(ft.Text("falta digitar o seu email",color="black"),bgcolor="red"))
        elif cpf.value == "":
            page.open(ft.SnackBar(ft.Text("falta digitar o seu cpf",color="black"),bgcolor="red"))
        elif telefone.value == "":
            page.open(ft.SnackBar(ft.Text("falta digitar o seu telefone",color="black"),bgcolor="red"))
        else:
            page.open(ft.SnackBar(ft.Text("voce esta cadastrado",color="black"),bgcolor="green"))

    nome = ft.TextField(label="nome:",width=200)
    email = ft.TextField(label="email:",width=200)
    cpf = ft.TextField(label="cpf:",width=200)
    telefone = ft.TextField(label="telefone:",width=200)
    confirmar = ft.ElevatedButton("cadastrar",width=200,bgcolor="green",color="black",on_click=click)

    page.snack_bar = ft.SnackBar(ft.Text("seu cadastro deu certo"))
    page.add(nome,email,cpf,telefone,confirmar)

ft.app(target=main)