from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)

# --- Menú Principal ---
@app.route('/')
def index():
    # Renderiza la página principal con los dos botones
    return render_template('index.html')

# --- Ej 1: Cálculo de Compras y Descuentos ---
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    # Precio tarro de pintura
    PRECIO_TARRO = 9000

    if request.method == 'GET':
        return render_template('ejercicio1.html')

    elif request.method == 'POST':
        try:
            # 1. Recoger datos
            nombre = request.form['nombre']
            edad = int(request.form['edad'])
            cantidad = int(request.form['cantidad'])

            # 2. Cálculo Inicial
            total_sin_descuento = cantidad * PRECIO_TARRO
            descuento_porc = 0.0

            # 3. Lógica de Descuentos
            if 18 <= edad <= 30:  # Edad entre 18 y 30 (15% de descuento)
                descuento_porc = 0.15
            elif edad > 30:  # Edad mayor a 30 (25% de descuento)
                descuento_porc = 0.25
            # Menores de 18 no tienen descuento (descuento_porc = 0.0)

            # 4. Cálculo Final
            descuento_monto = total_sin_descuento * descuento_porc
            total_a_pagar = total_sin_descuento - descuento_monto

            # 5. Renderizar resultados
            return render_template('ejercicio1.html',
                                   nombre=nombre,
                                   total_sin_descuento=f"{total_sin_descuento:,.0f}",  # Formato con separador de miles
                                   descuento_monto=f"{descuento_monto:,.1f}",
                                   total_a_pagar=f"{total_a_pagar:,.1f}",
                                   nombre_val=nombre, edad_val=edad, cantidad_val=cantidad)

        except ValueError:
            return render_template('ejercicio1.html', error="Error: Edad y cantidad deben ser números.")


# --- Ej 2: Inicio de Sesión ---
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'GET':
        return render_template('ejercicio2.html')

    elif request.method == 'POST':
        # 1. Recoger credenciales
        usuario_ingresado = request.form['usuario'].lower()  # Convertir a minúsculas para seguridad
        contrasena_ingresada = request.form['contrasena']

        mensaje = ""

        # 2. Lógica de Verificación
        if usuario_ingresado == "juan" and contrasena_ingresada == "admin":  # Usuario 1
            mensaje = f"Bienvenido de nuevo Administrador,  {usuario_ingresado}"
        elif usuario_ingresado == "pepe" and contrasena_ingresada == "user":  # Usuario 2
            mensaje = f"Bienvenido de nuevo usuario,  {usuario_ingresado}"
        else:  # Credenciales incorrectas
            mensaje = "Usuario o contraseña incorrectos:("

        # 3. Renderizar resultado
        return render_template('ejercicio2.html',
                               mensaje=mensaje,
                               usuario_val=usuario_ingresado)


# --- Ejecutar la aplicación ---
if __name__ == '__main__':
    app.run(debug=True)