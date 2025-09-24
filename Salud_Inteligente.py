import math
import sys

def leer_float(mensaje, minimo=None, maximo=None):
    while True:
        try:
            val = float(input(mensaje)) 
            if minimo is not None and val < minimo:
                print(f"❗ El valor debe ser ≥ {minimo}")
                continue
            if maximo is not None and val > maximo:
                print(f"❗ El valor debe ser ≤ {maximo}")
                continue
            return val
        except ValueError:
            print("❗ Entrada inválida. Intenta de nuevo (usa solo números).")
            
def leer_int(mensaje, minimo=None, maximo=None):
    while True:
        try:
            val = int(input(mensaje))
            if minimo is not None and val < minimo:
                print(f"❗ El valor debe ser ≥ {minimo}")
                continue
            if maximo is not None and val > maximo:
                print(f"❗ El valor debe ser ≤ {maximo}")
                continue
            return val
        except ValueError:
            print("❗ Entrada inválida. Intenta de nuevo (usa solo números enteros).")

def calcular_imc():
    print("\n=== MÓDULO IMC ===")
    peso = leer_float("Ingresa tu peso (kg): ", minimo=20, maximo=400)
    est = leer_float("Ingresa tu estatura (m): ", minimo=1.0, maximo=2.5)
    imc = peso / (est ** 2)
    print(f"📊 Tu IMC es: {imc:.2f}")
    
    if imc < 18.5:
        clas = "Bajo peso"
        sugerencia = "Aumenta el aporte calórico con alimentos nutritivos y consulta a un profesional."
    elif imc < 25:
        clas = "Normal"
        sugerencia = "Mantén una dieta equilibrada y actividad física regular."
    elif imc < 30:
        clas = "Sobrepeso"
        sugerencia = "Considera ajustar tu dieta y aumentar la actividad física."
    else:
        clas = "Obesidad"
        sugerencia = "Busca acompañamiento profesional para un plan integral."
        
    print(f"Resultado: {clas}")
    print(f"Sugerencia: {sugerencia}\n")
    return {"modulo": "IMC", "valor": round(imc, 2), "clasificación": clas}

def sueno_recomendado():
    print("\n=== MÓDULO SUEÑO RECOMENDADO ===")
    edad = leer_int("Ingresa tu edad: ", minimo=1, maximo=110)
    
    if 6 <= edad <= 12:
        rango = (9, 12)
    elif 13 <= edad <= 18:
        rango = (8, 10)
    elif 19 <= edad <= 64:
        rango = (7, 9)
    else: 
        rango = (7, 8)
    
    horas_dormidas = leer_float("¿Cuántas horas dormiste anoche?: ", minimo=0, maximo=24)
    print(f"🛌 Recomendación para tu edad: {rango[0]} a {rango[1]} h.")
    
    if horas_dormidas < rango[0]:
        estado = "Déficit"
        tip = "Intenta dormir más temprano, reduce pantallas 1h antes y crea una rutina constante."
    elif horas_dormidas > rango[1]:
        estado = "Exceso"
        tip = "Si duermes de más frecuentemente, revisa tu higiene del sueño y hábitos diarios."
    else:
        estado = "Adecuado"
        tip = "¡Bien! Mantén horarios regulares y evita cafeína tarde."
    
    print(f"Estado de tu última noche: {estado}")
    print(f"Tip: {tip}\n")
    return {
        "modulo": "Sueño",
        "edad": edad,
        "recomendacion": f"{rango[0]}-{rango[1]} h",
        "ultima_noche": horas_dormidas,
        "estado": estado
    }

def tiempo_pantalla():
    print("\n=== MÓDULO TIEMPO DE PANTALLA ===")
    edad = leer_int("Ingresa tu edad: ", minimo=1, maximo=110)
    
    if edad < 2:
        limite = 0
    elif 2 <= edad <= 5:
        limite = 1
    elif 6 <= edad <= 17:
        limite = 2
    else:
        limite = 2
    
    print("Registra tu tiempo promedio diario (en horas) de esta semana.")
    dias = ["Lun", "Mar", "Mie", "Jue", "Vie", "Sab", "Dom"]
    horas_semana = []
    i = 0
    while i < 7: 
        h = leer_float(f"{dias[i]}:", minimo=0, maximo=24)
        horas_semana.append(h)
        i += 1
    
    promedio = sum(horas_semana) / 7
    print(f"\n📱 Límite orientativo (uso recreativo) para tu edad: ≤ {limite} h/día")
    print(f"Promedio semanal ingresado: {promedio:.2f} h/día")
    
    if promedio <= limite:
        estado = "Adecuado" 
        consejo = "Mantén pausas activas (20-20-20) y evita pantallas 1h antes de dormir."
    elif promedio <= limite + 1:
        estado = "Moderado"
        consejo = "Reduce 15-20 min/día y añade 1-2 pausas activas adicionales"
    else:
        estado = "Alto"
        consejo = "Establece franjas sin pantallas y metas de reducción progresiva (-30 min/día)."
        
    print(f"Estado: {estado}")
    print(f"Consejo: {consejo}\n")
    return {
        "modulo": "Pantalla",
        "edad": edad,
        "promedio_horas_dia": round(promedio, 2),
        "limite_sugerido": limite,
        "estado": estado
    }
    
def pausas_activas():
    print("\n=== MÓDULO PAUSAS & ERGONOMÍA ===")
    print("Regla 20-20-20: cada 20 minutos, mira algo a 6 metros (20 pies) por 20 segundos")
    print("Postura: pies apoyados, espalda recta, pantalla a la altura de los ojos.")
    print("Hidratación: 6-8 vasos de agua al día (ajusta por clima/actividad).")
    print("Te daré 3 recordatorios. Presiona Enter para continuar cada uno. \n")
    
    recordatorios = [
        "🔔 Parpadea intencionalmente 10 veces para lubricar tus ojos.",
        "🔔 Rota hombros y cuello suavemente por 30 segundos.",
        "🔔 Levántate, estírate y da 20 pasos."
    ]
    idx = 0
    while idx < len(recordatorios):
        input(recordatorios[idx] + " (enter para continuar)")
        idx += 1
          
    print("✅ ¡Listo! Integra estas pausas en tu rutina. \n")
    return {"modulo": "Pausas", "recordatorios": len(recordatorios)}

def menu():
    print("\n===== SALUD INTELIGENTE =====")
    print("1) IMC y clasificación")
    print("2) Sueño recomendado")
    print("3) Tiempo de pantalla (promedio semanal)")
    print("4) Pausas activas & ergonomía")
    print("5) Ver reporte de esta sesión")
    print("6) Salir")
    
def ver_reporte(historial):
    if not historial:
        print("\n(No hay registros todavía)\n")
        return
    print("\n===== REPORTE DE SESIÓN =====")
    for item in historial:
        if item["modulo"] == "IMC":
            print(f"- IMC: {item['valor']} → {item['clasificación']}")
        elif item["modulo"] == "Sueño":
            print(f"- Sueño: edad {item['edad']} │ recomendación {item['recomendacion']} │ última noche {item['ultima_noche']} h → {item['estado']}")
        elif item["modulo"] == "Pantalla":
            print(f"- Pantalla: edad {item['edad']} │ promedio {item['promedio_horas_dia']} h/día (límite) {item['limite_sugerido']} →  {item['estado']}")
        elif item["modulo"] == "Pausas":
            print(f"- Pausas: {item['recordatorios']} recordatorios completados")
    print("==========================\n")
  
def main():
    historial = []
    opcion = 0
    while opcion != 6:
        menu()
        opcion = leer_int("Elige una opción: ", minimo=1, maximo=6)
        
        if opcion == 1:
            historial.append(calcular_imc())
        elif opcion == 2:
            historial.append(sueno_recomendado())
        elif opcion == 3:
            historial.append(tiempo_pantalla())
        elif opcion == 4:
            historial.append(pausas_activas())
        elif opcion == 5:
            ver_reporte(historial)
        elif opcion == 6:
            print("\n 👋 Gracias por usar Salud Inteligente.")
            print("❗ Aviso: Esta app es educativa y no sustituye asesoría médica. \n")
            break
        
if __name__ == "__main__":
    main()