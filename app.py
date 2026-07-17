# import os
# from flask import Flask, request, jsonify
# from supabase import create_client, Client
# from dotenv import load_dotenv

# load_dotenv()

# app = Flask(__name__)

# supabase: Client = create_client(
#     os.environ.get("SUPABASE_URL"),
#     os.environ.get("SUPABASE_KEY")
# )

# @app.route('/')
# def index():
#     response = supabase.table('usuarios').select("*").execute()
#     todos = response.data

#     # html = '<h1>GGERNI</h1><ul>'
#     # for todo in todos:
#     #     html += f'<li>{todo["nombre"]}</li>'
#     # html += '</ul>'

#     return jsonify(response.data)

# @app.route('/usuarios', methods=['POST'])
# def crear_usuario():
#     datos = request.json

#     response = (
#         supabase.
#         table('usuarios')
#         .insert({
#                 "nombre": datos["nombre"],
#                 "apellido": datos["apellido"],
#                 "correo": datos["correo"],
#                 "clave": datos["clave"],
#                 "telefono": datos["telefono"],
#                 "edad": datos["edad"]
#             })
#             .execute()
#     )

#     return jsonify(response.data), 201

# if __name__ == '__main__':
#     app.run(debug=True)

# Asignacion Reto Backend

# from flask import Flask, request, jsonify

# app = Flask(__name__)

# # Función auxiliar para verificar si un número es primo (individual)
# def es_primo(n):
#     if n < 2:
#         return False
#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False
#     return True

# # 1. Suma de dígitos de un número de dos dígitos
# @app.route('/ejercicio1', methods=['POST'])
# def ejercicio1():
#     data = request.get_json()
#     num = abs(data.get('numero'))
#     if 10 <= num <= 99:
#         suma = (num // 10) + (num % 10)
#         return jsonify({"resultado": f"La suma de los dígitos es {suma}"})
#     return jsonify({"error": "Debe ser un número de dos dígitos"}), 400

# # 2. Determinar si es primo y además negativo (dos dígitos)
# @app.route('/ejercicio2', methods=['POST'])
# def ejercicio2():
#     data = request.get_json()
#     num = data.get('numero')
#     if 10 <= abs(num) <= 99:
#         # Por definición matemática, los primos suelen considerarse positivos,
#         # pero evaluamos ambas condiciones por separado según el enunciado.
#         primo = es_primo(num)
#         negativo = num < 0
#         return jsonify({"es_primo": primo, "es_negativo": negativo})
#     return jsonify({"error": "Debe ser un número de dos dígitos"}), 400

# # 3. Determinar si ambos dígitos son primos
# @app.route('/ejercicio3', methods=['POST'])
# def ejercicio3():
#     data = request.get_json()
#     num = abs(data.get('numero'))
#     if 10 <= num <= 99:
#         d1 = num // 10
#         d2 = num % 10
#         return jsonify({"digito_1_primo": es_primo(d1), "digito_2_primo": es_primo(d2)})
#     return jsonify({"error": "Debe ser un número de dos dígitos"}), 400

# # 4. Determinar si la suma de dos números de dos dígitos es par
# @app.route('/ejercicio4', methods=['POST'])
# def ejercicio4():
#     data = request.get_json()
#     n1 = data.get('numero1')
#     n2 = data.get('numero2')
#     if 10 <= abs(n1) <= 99 and 10 <= abs(n2) <= 99:
#         suma = n1 + n2
#         es_par = suma % 2 == 0
#         return jsonify({"suma": suma, "es_par": es_par})
#     return jsonify({"error": "Ambos deben ser números de dos dígitos"}), 400

# # 5. Posición del mayor dígito en un número de tres dígitos
# @app.route('/ejercicio5', methods=['POST'])
# def ejercicio5():
#     data = request.get_json()
#     num = abs(data.get('numero'))
#     if 100 <= num <= 999:
#         s_num = str(num)
#         mayor = max(s_num)
#         # Retorna la posición (1 de izquierda a derecha)
#         posicion = s_num.index(mayor) + 1 
#         return jsonify({"mayor_digito": int(mayor), "posicion_desde_izquierda": posicion})
#     return jsonify({"error": "Debe ser un número de tres dígitos"}), 400

# # 6. Determinar si algún dígito de tres dígitos es múltiplo de los otros
# @app.route('/ejercicio6', methods=['POST'])
# def ejercicio6():
#     data = request.get_json()
#     num = abs(data.get('numero'))
#     if 100 <= num <= 999:
#         d1, d2, d3 = int(str(num)[0]), int(str(num)[1]), int(str(num)[2])
        
#         # Función interna para evitar división por cero
#         def es_multiplo(a, b):
#             return b != 0 and a % b == 0

#         res1 = es_multiplo(d1, d2) and es_multiplo(d1, d3)
#         res2 = es_multiplo(d2, d1) and es_multiplo(d2, d3)
#         res3 = es_multiplo(d3, d1) and es_multiplo(d3, d2)
        
#         múltiplo_encontrado = res1 or res2 or res3
#         return jsonify({"algun_digito_es_multiplo_de_los_otros": múltiplo_encontrado})
#     return jsonify({"error": "Debe ser un número de tres dígitos"}), 400

# # 7. Mayor de tres números usando solo DOS variables
# @app.route('/ejercicio7', methods=['POST'])
# def ejercicio7():
#     data = request.get_json()
#     # Variable 1: Almacena los números que vienen del JSON secuencialmente
#     # Variable 2: Almacena el mayor actual (inicializado con el primero)
    
#     v1 = data.get('n1') 
#     v2 = v1             
    
#     v1 = data.get('n2')
#     if v1 > v2:
#         v2 = v1
        
#     v1 = data.get('n3')
#     if v1 > v2:
#         v2 = v1
        
#     return jsonify({"el_mayor_es": v2})

# # 8. Determinar si un número de 5 dígitos es Capicúa
# @app.route('/ejercicio8', methods=['POST'])
# def ejercicio8():
#     data = request.get_json()
#     num = abs(data.get('numero'))
#     if 10000 <= num <= 99999:
#         s_num = str(num)
#         es_capicua = s_num == s_num[::-1]
#         return jsonify({"es_capicua": es_capicua})
#     return jsonify({"error": "Debe ser un número de cinco dígitos"}), 400

# # 9. Determinar si el segundo dígito es igual al penúltimo (4 dígitos)
# @app.route('/ejercicio9', methods=['POST'])
# def ejercicio9():
#     data = request.get_json()
#     num = abs(data.get('numero'))
#     if 1000 <= num <= 9999:
#         s_num = str(num)
#         segundo = s_num[1]
#         penultimo = s_num[-2] # En 4 dígitos, el índice 2 (penúltimo) es igual al segundo (índice 1). 
#         # Nota: En un número de exactamente 4 dígitos, el segundo y el penúltimo son físicamente la misma posición.
#         return jsonify({"segundo_digito": int(segundo), "penultimo_digito": int(penultimo), "son_iguales": segundo == penultimo})
#     return jsonify({"error": "Debe ser un número de cuatro dígitos"}), 400

# # 10. Mostrar rango si la diferencia es <= 10
# @app.route('/ejercicio10', methods=['POST'])
# def ejercicio10():
#     data = request.get_json()
#     n1 = data.get('numero1')
#     n2 = data.get('numero2')
    
#     diferencia = abs(n1 - n2)
#     if diferencia <= 10:
#         menor = min(n1, n2)
#         mayor = max(n1, n2)
#         # Comprendidos entre el menor y el mayor (excluyendo o incluyendo extremos, aquí incluyente)
#         lista_numeros = list(range(menor, mayor + 1))
#         return jsonify({"cumple_condicion": True, "numeros_comprendidos": lista_numeros})
    
#     return jsonify({"cumple_condicion": False, "mensaje": "La diferencia es mayor a 10"})

# if __name__ == '__main__':
#     app.run(debug=True, port=5000)

# import os
# import jwt
# from datetime import datetime, timedelta
# from functools import wraps
# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from dotenv import load_dotenv
# from supabase import create_client, Client
# from werkzeug.security import generate_password_hash, check_password_hash

# # ==========================

# # Configuración inicial

# # ==========================



# load_dotenv()



# app = Flask(__name__)



# # Permitir peticiones desde React

# CORS(app, origins=["http://localhost:5173"])



# SECRET_KEY = "secret"



# supabase: Client = create_client(

#     os.getenv("SUPABASE_URL"),

#     os.getenv("SUPABASE_KEY")

# )



# # ==========================

# # Middleware JWT

# # ==========================



# def verify_token(func):

#     @wraps(func)

#     def wrapper(*args, **kwargs):

#         auth_header = request.headers.get("Authorization")



#         if not auth_header:

#             return jsonify({"message": "Token not provided"}), 401



#         parts = auth_header.split()



#         if len(parts) != 2 or parts[0].lower() != "bearer":

#             return jsonify({"message": "Invalid token format"}), 401



#         token = parts[1]



#         try:

#             payload = jwt.decode(

#                 token,

#                 SECRET_KEY,

#                 algorithms=["HS256"]

#             )



#             request.username = payload["username"]



#         except jwt.ExpiredSignatureError:

#             return jsonify({"message": "Token expired"}), 403



#         except jwt.InvalidTokenError:

#             return jsonify({"message": "Invalid token"}), 403



#         return func(*args, **kwargs)



#     return wrapper



# # ==========================

# # Crear usuario

# # ==========================



# @app.route("/usuarios", methods=["POST"])

# def crear_usuario():

#     try:

#         datos = request.get_json()



#         password_hash = generate_password_hash(datos["clave"])



#         response = (

#             supabase

#             .table("estudiantes")

#             .insert({

#                 "id": datos["id"],

#                 "nombre": datos["nombre"],

#                 "correo": datos["correo"],

#                 "edad": datos["edad"]

#             })

#             .execute()

#         )



#         return jsonify(response.data), 201



#     except Exception as e:

#         return jsonify({

#             "message": "Error creating user",

#             "error": str(e)

#         }), 500



# # ==========================

# # Listar usuarios

# # ==========================



# @app.route("/usuarios", methods=["GET"])

# def listar_usuarios():

#     try:

#         response = (

#             supabase

#             .table("usuarios")

#             .select("id,nombre,apellido,correo,telefono,edad,clave")

#             .execute()

#         )



#         return jsonify(response.data), 200



#     except Exception as e:

#         return jsonify({

#             "message": "Error retrieving users",

#             "error": str(e)

#         }), 500



# # ==========================

# # Login

# # ==========================



# @app.route("/login", methods=["POST"])

# def login():

#     try:

#         datos = request.get_json()



#         username = datos.get("username")

#         password = datos.get("password")



#         if not username or not password:

#             return jsonify({

#                 "message": "Username and password are required"

#             }), 400



#         response = (

#             supabase

#             .table("usuarios")

#             .select("*")

#             .eq("correo", username)

#             .limit(1)

#             .execute()

#         )



#         if len(response.data) == 0:

#             return jsonify({

#                 "message": "Authentication failed"

#             }), 401



#         usuario = response.data[0]



#         if not check_password_hash(

#             usuario["clave"],

#             password

#         ):

#             return jsonify({

#                 "message": "Authentication failed"

#             }), 401



#         token = jwt.encode(

#             {

#                 "username": username,

#                 "exp": datetime.utcnow() + timedelta(hours=2)

#             },

#             SECRET_KEY,

#             algorithm="HS256"

#         )



#         return jsonify({

#             "token": token

#         }), 200



#     except Exception as e:

#         return jsonify({

#             "message": "Internal server error",

#             "error": str(e)

#         }), 500



# # ==========================

# # Ruta protegida

# # ==========================



# @app.route("/protected", methods=["GET"])

# @verify_token

# def protected():

#     return jsonify({

#         "message": f"Welcome {request.username}"

#     }), 200



# # ==========================

# # Ejecutar aplicación

# # ==========================



# if __name__ == "__main__":

#     app.run(

#         host="0.0.0.0",

#         port=5001,

#         debug=True

#     )

import os

from flask import Flask, request, jsonify
from flask_cors import CORS

from dotenv import load_dotenv
from supabase import create_client, Client


# ==========================
# Configuración
# ==========================

load_dotenv()

app = Flask(__name__)

CORS(app, origins=["http://localhost:5173"])


supabase: Client = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY")
)


# ==========================
# Crear estudiante
# ==========================

@app.route("/usuarios", methods=["POST"])
def crear_usuario():

    try:

        datos = request.get_json()


        response = (

            supabase

            .table("estudiantes")

            .insert({

                "nombre": datos["nombre"],

                "correo": datos["correo"],

                "edad": datos["edad"]

            })

            .execute()

        )


        return jsonify(response.data), 201



    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500




# ==========================
# Obtener estudiantes
# ==========================

@app.route("/usuarios", methods=["GET"])
def listar_usuarios():

    try:

        response = (

            supabase

            .table("estudiantes")

            .select("*")

            .execute()

        )


        return jsonify(response.data), 200



    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500




# ==========================
# Ejecutar
# ==========================

if __name__ == "__main__":

    app.run(

        host="0.0.0.0",

        port=5001,

        debug=True

    )