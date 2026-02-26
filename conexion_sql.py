from sqlalchemy import create_engine, text

user = "root"
passw = "MuchoDinero7"
host = "localhost"
port = "3306"
db = "vehiculos"
table = "carros"

engine = create_engine(f"mysql+pymysql://{user}:{passw}@{host}:{port}/{db}")
obj_connection = engine.connect()

def save_car(modelo, serie, marca, color, valor):
    query = f"INSERT INTO {table} (modelo, serie, marca, color, valor) VALUES ({modelo},'{serie}','{marca}','{color}',{valor})"
    obj_connection.execute(text(query))
    obj_connection.commit()
    print("Registro guardado")

def read_car(serie):
    query = f"SELECT * FROM {table} WHERE serie = '{serie}'"
    data_obj = obj_connection.execute(text(query))
    data_table = data_obj.fetchall()
    return data_table

