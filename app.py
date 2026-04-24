from flask import Flask, jsonify,render_template
import pymysql

app = Flask(__name__)

#conexion a la BD tienda_db en mysql
def getConexion():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="tiendas_db"
    )

@app.route('/testdb')
def test():
    conexion = getConexion()
    cursor = conexion.cursor()
    sql = "SELECT 1"
    cursor.execute(sql)
    cursor.close()
    conexion.close()
    return "conexion exitosa!!!"

@app.route('/')
def inicio():
    #return "Servidor Flask funcionando!!!"
    return render_template('index.html')
#ENDPOINT GET /categorias
@app.route('/categorias', methods=['GET'])
def listar_categorias():
    conexion = getConexion()
    cursor = conexion.cursor()
    sql = "SELECT id, nombre FROM categoria"
    cursor.execute(sql)
    datos = cursor.fetchall()

    if not datos:
        msg = {
            "mensage": "No existen categorias!!"
        }
        return jsonify(msg)
   
    categorias = []
    for fila in datos:
        categorias.append(
            {
                "id": fila[0],
                "nombre": fila[1]
            }
        )
    cursor.close()
    conexion.close()
    return jsonify(categorias)

#ENDPOINT GET /productos
@app.route('/productos', methods=['GET'])
def listar_productos():
    conexion = getConexion()
    cursor = conexion.cursor()
    sql = "SELECT id, nombre, precio, stock, categoria_id FROM producto"
    cursor.execute(sql)
    datos = cursor.fetchall()

    if not datos:
        msg = {
            "mensage": "No existen productos!!"
        }
        return jsonify(msg)
   
    productos = []
    for fila in datos:
        productos.append(
            {
                "id": fila[0],
                "nombre": fila[1],
                "precio": float(fila[2]),
                "stock": fila[3],
                "categoria_id": fila[4]
            }
        )
    cursor.close()
    conexion.close()
    return jsonify(productos)

# endpoint GET /productos/<id>
@app.route('/productos/<int:id>', methods=['GET'])
def producto_id(id):
    conexion = getConexion()
    cursor = conexion.cursor()
    sql = """SELECT id, nombre, precio, stock, categoria_id
             FROM producto
             WHERE id = %s"""
    cursor.execute(sql,(id,))
    datos = cursor.fetchone()

    if datos is None:
        msg = {
            "mensage": "No existe producto!!"
        }
        cursor.close()
        conexion.close()
        return jsonify(msg)

    producto = {
        "id": datos[0],
        "nombre": datos[1],
        "precio": float(datos[2]),
        "stock": datos[3],
        "categoria_id": datos[4]
    }

    cursor.close()
    conexion.close()
    return jsonify(producto)

#ENDPOINT GET /categorias/id
@app.route('/categorias/<int:id>', methods=['GET'])
def listarcategoriaID(id):
    conexion = getConexion()
    cursor = conexion.cursor()
    sql = """SELECT id, nombre
             FROM categoria
             WHERE id = %s"""
   
    cursor.execute(sql, (id,))
    datos = cursor.fetchone()
    cursor.close()
    conexion.close()

    if datos is None:
        msg = {
            "mensage": "No existe categoria!!"
        }
        return jsonify(msg)

    categoria = {
        "id": datos[0],
        "nombre": datos[1]
    }

    return jsonify(categoria)

#CODIGO QUE VENDRA SEGUNDA CLASE FLASK-MYSQL

#
@app.route('/productos_categoria',methods=['GET'])
def productos_con_categoria():
    conexion = getConexion()
    cursor = conexion.cursor()
    sql = """SELECT p.id,p.nombre,p.precio,p.stock,c.nombre 
             FROM producto p
             JOIN categoria c ON c.id=p.categoria_id"""
    cursor.execute(sql)
    datos =cursor.fetchall()
    productos=[]
    for fila in datos:
        productos.append(
            {
                "id": fila[0],
                "nombre": fila[1],
                "precio": float(fila[2]),
                "stock": fila[3],
                "categoria": fila[4]
            }
        )
    cursor.close()
    return jsonify(productos)

#ENPOIN
@app.route('/productos/categoria/<int:id>',methods=['GET']) 
def productos_por_categoria(id):   
    conexion = getConexion()
    cursor = conexion.cursor()
    sql = """SELECT p.id,p.nombre,p.precio,p.stock,c.nombre,c.id FROM producto p
             JOIN categoria c ON c.id=p.categoria_id
             WHERE c.id=%s"""
    cursor.execute(sql,(id))
    datos =cursor.fetchall()
    productos=[]
    for fila in datos:
        productos.append(
            {
                "id": fila[0],
                "nombre": fila[1],
                "precio": float(fila[2]),
                "stock": fila[3],
                "categoria": fila[4],
                "categoria_id":fila[5]
            }
        )
    cursor.close()
    return jsonify(productos)
#producto mayor 
# endpoint GET /productos/mayor
@app.route('/productos/mayor', methods=['GET'])
def productomayor():
    conexion = getConexion()
    cursor = conexion.cursor()
    sql = """SELECT id, nombre, precio, stock, categoria_id
             FROM producto ORDER BY precio DESC LIMIT 1"""
    cursor.execute(sql)
    datos = cursor.fetchone()

    if datos is None:
        msg = {
            "mensage": "No existe producto!!"
        }
        cursor.close()
        conexion.close()
        return jsonify(msg)

    producto = {
        "id": datos[0],
        "nombre": datos[1],
        "precio": float(datos[2]),
        "stock": datos[3],
        "categoria_id": datos[4]
    }

    cursor.close()
    conexion.close()
    return jsonify(producto)

#producto con poco stock
# endpoint GET /productos/Stock_menor
@app.route('/productos/Stock_menor', methods=['GET'])
def producto_Stock():
    conexion = getConexion()
    cursor = conexion.cursor()
    sql = """SELECT id, nombre, precio, stock, categoria_id
             FROM producto ORDER BY stock ASC LIMIT 1"""
    cursor.execute(sql)
    datos = cursor.fetchone()

    if datos is None:
        msg = {
            "mensage": "No existe producto!!"
        }
        cursor.close()
        conexion.close()
        return jsonify(msg)

    producto = {
        "id": datos[0],
        "nombre": datos[1],
        "precio": float(datos[2]),
        "stock": datos[3],
        "categoria_id": datos[4]
    }
    cursor.close()
    conexion.close()
    return jsonify(producto)

@app.route('/productos/cantidad', methods=['GET'])
def productoCantidad():
    conexion = getConexion()
    cursor = conexion.cursor()
    
    sql = """SELECT c.id, c.nombre, COUNT(p.id) AS cantidad_productos 
             FROM categoria c
             JOIN producto p ON c.id = p.categoria_id
             GROUP BY c.id, c.nombre
             ORDER BY cantidad_productos DESC"""
    
    cursor.execute(sql)
    datos = cursor.fetchall()

    if not datos:
        cursor.close()
        conexion.close()
        return jsonify({"mensaje": "No existen datos!!"})

    resultado = []
    for fila in datos:
        resultado.append({
            "id": fila[0],
            "nombre": fila[1],
            "cantidad_productos": fila[2]
        })

    cursor.close()
    conexion.close()
    return jsonify(resultado)

if __name__ == "__main__":
    app.run(debug=True)
