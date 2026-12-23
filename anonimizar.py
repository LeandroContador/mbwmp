# -*- coding: utf-8 -*-
# Trata os dados do index.html: nomes proprios de pessoas viram sobrenome do socio
# (ou papel/generico), mantendo empresas e orgaos. Roda sobre o index.html da
# propria pasta. Chamado automaticamente pelo publicar.ps1 apos copiar o dashboard.
import io, os

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "index.html")

with io.open(path, "r", encoding="utf-8") as fh:
    t = fh.read()

repl = [
    # SOCIOS -> sobrenome
    ("ANTONIO ALBERTO DA COSTA PIMENTEL", "Pimentel"),
    ("Antonio Alberto da Costa Pimentel", "Pimentel"),
    ("Antonio Alberto Pimentel", "Pimentel"),
    ("Antonio Alberto (Pimentel)", "Pimentel"),
    ("Antonio Alberto", "Pimentel"),
    ("Antonio Pimentel", "Pimentel"),
    ("Antonio", "Pimentel"),
    ("VINÍCIUS BRITO DA SILVA MACHADO", "Machado"),
    ("Vinicius Brito da Silva Machado", "Machado"),
    ("Vinícius Machado", "Machado"),
    ("Vinícius", "Machado"),
    ("Vinicius", "Machado"),
    ("STEPHANIE MACHADO VIEIRA BRITO", "Brito"),
    ("Stephanie Machado Vieira Brito", "Brito"),
    ("Stephanie (Machado/Brito)", "Brito"),
    ("Stephanie Brito", "Brito"),
    ("Stephanie", "Brito"),
    ("MARLLINGTON KLABIN WILL", "Will"),
    ("Marllington Klabin Will", "Will"),
    ("Marllington Will", "Will"),
    ("Marllington (Will)", "Will"),
    ("MARLLINGTON", "Will"),
    ("Marllington", "Will"),
    ("JULYANNE CRISTINE BARBOSA DE MACEDO DOS SANTOS", "Macedo"),
    ("Julyanne Macedo", "Macedo"),
    ("Julyanne", "Macedo"),
    # CLIENTES (pessoa) com socio conhecido -> sobrenome do socio
    ("LILIAN GOMES DOS SANTOS", "Pimentel"),
    ("Lilian Gomes Santos", "Pimentel"),
    ("Lillian Gomes", "Pimentel"),
    ("Lilian Gomes", "Pimentel"),
    ("Lilian Santos", "Pimentel"),
    ("Lilian", "Pimentel"),
    ("MARCO APOLO SANTANA LEÃO", "Pimentel"),
    ("Marco Apolo Santana Leão", "Pimentel"),
    ("Marco Apollo", "Pimentel"),
    ("Marco Apolo", "Pimentel"),
    ("ROBERTO NAZARENO ALBUQUERQUE DA SILVA", "Pimentel"),
    ("Roberto Nazareno Albuquerque da Silva", "Pimentel"),
    ("Roberto Nazareno Abuquerque da Silva", "Pimentel"),
    ("Roberto Nazareno", "Pimentel"),
    ("Roberto", "Pimentel"),
    ("Mayka Danielle Brito Amaral", "Macedo"),
    ("Mayka Danielle B. Amaral", "Macedo"),
    ("Mayka Danielle", "Macedo"),
    ("Mayka", "Macedo"),
    ("Carlos Augusto Age de Carvalho Junior", "Will"),
    ("Carlos Augusto", "Will"),
    ("FRANCINETE PALHETA LEÃO DE SALES", "Will"),
    ("Francinete Palheta Leão de Sales", "Will"),
    ("Francinete P. Leão de Sales", "Will"),
    ("Francinete", "Will"),
    # TERCEIROS pessoa fisica -> papel
    ("Cristiane Freitas Nicolau", "Locador"),
    ("Cristiane Freitas", "Locador"),
    ("Marcos Venicius Pires De Souza", "Fornecedor"),
    ("Ana Teresa Macedo Alves dos Santos", "Assessoria de comunicação"),
    ("Ana Teresa", "Assessoria de comunicação"),
    ("Ronaldo Alexandre Maues da Graca", "Estagiário"),
    ("Ronaldo Alexandre", "Estagiário"),
    ("MAIRE SILVA DA SILVA", "Estagiário"),
    ("Maire Silva da Silva", "Estagiário"),
    ("Maire Silva", "Estagiário"),
    ("Alessandra", "Estagiário"),
    ("ANAKELLI DO SOCORRO VILHENA ALVES", "Fornecedor"),
    ("Bruno Cesar Vilhena Teixeira", "Prestador de T.I."),
    # CLIENTES (pessoa) sem socio identificado -> generico
    ("Marina Ara de Farias", "Cliente"),
    ("Marina Farias", "Cliente"),
    ("Fábio Barros", "Cliente"),
    ("Cleidy Borges da Silva", "Cliente"),
    ("Cleidy Borges", "Cliente"),
    ("Cleide Borges", "Cliente"),
]
repl.sort(key=lambda p: len(p[0]), reverse=True)
for old, new in repl:
    t = t.replace(old, new)

# limpezas pontuais
t = t.replace("cliente Cliente", "cliente").replace("Cliente Cliente", "Cliente")
t = t.replace("no mes) - Ronaldo", "no mes)")
t = t.replace("prestado a a ", "prestado a ")

with io.open(path, "w", encoding="utf-8") as fh:
    fh.write(t)

# verificacao final
restos = ["Vinicius","Vinícius","Stephanie","Antonio","Marllington","Julyanne",
          "Lilian","Lillian","Marco Apol","Roberto","Mayka","Cristiane","Bruno",
          "Marina","Fábio","Cleidy","Cleide","Ronaldo","Maire","Alessandra",
          "ANAKELLI","Francinete","Ana Teresa","Leão de Sales","Palheta",
          "Nicolau","Vilhena","Maues","Pires De Souza",
          "Carlos Augusto","Age de Carvalho","MAIRE"]
achou = [(k, t.count(k)) for k in restos if t.count(k)]
if achou:
    print("ATENCAO - nomes pessoais residuais:", achou)
    raise SystemExit(1)
print("OK - index.html tratado, sem nomes pessoais residuais.")
