from sqlalchemy import create_engine, text

engine = create_engine("sqlite:///pets.db", echo=True)

with engine.connect() as conexao:
    resultado = conexao.execute(text("SELECT * FROM tutores"))
    for tutor in resultado:
        print(tutor)