from tkinter import *
from tkinter import messagebox
import logicaJuego

ventana = Tk()
ventana.title("Guía de Supervivencia - Programación Móvil")
ventana.geometry("700x500")
ventana.config(bg="#0f172a")

# ---------------- FUNCION CAMBIO DE FRAME ----------------
# Oculta todos los frames y muestra solo el seleccionado
def mostrar_frame(frame):
    for f in frames:
        f.pack_forget()
    frame.pack(fill="both", expand=True)

# ================== INICIO ==================
frame_inicio = Frame(ventana, bg="#0f172a")

Label(
    frame_inicio, 
    text="Bienvenido Aventurero", 
    font=("Arial", 18), 
    fg="white", 
    bg="#0f172a"
).pack(pady=20)

Label(
    frame_inicio, 
    text="Sobrevive completando cada reto", 
    fg="white", 
    bg="#0f172a"
).pack()

Button(
    frame_inicio, 
    text="Comenzar", 
    command=lambda: mostrar_frame(frame_reglas)
).pack(pady=20)

#Ventana de reglas
frame_reglas = Frame(ventana, bg="#0f172a")

frame_reglas_info = Frame(frame_reglas, bg="#0f172a")
frame_reglas_preguntas = Frame(frame_reglas, bg="#0f172a")

Label(
    frame_reglas_info, 
    text=" Cámara de las Reglas", 
    fg="white", 
    bg="#0f172a"
).pack(pady=10)

Label( frame_reglas_info, 
      text="1. Debes tener mínimo 80% de asistencia y trabajos para ser evaluado.\n" 
      "2. Solo se permiten 10 minutos de tolerancia al inicio de clase.\n" 
      "3. Las faltas deben justificarse en menos de 24 horas.\n" 
      "4. Las tareas se deberan entregar en Classroom en tiempo y forma.\n" 
      "5. El plagio o copia provoca reprobación automática en la materia.\n"
      "6. El respeto es fundamental, tres incidencias de este tipo el alumno no tendrá derecho a examen final o parcial.\n" 
      "7. Solo se permitira el uso del celular o laptop para actividades de clase.", 
      fg="lightgreen", 
      bg="#0f172a" 
).pack()

# Cambia a preguntas
def ir_reglas_preguntas():
    frame_reglas_info.pack_forget()
    frame_reglas_preguntas.pack(fill="both", expand=True)

Button(
    frame_reglas_info, 
    text="Ir a preguntas", 
    command=ir_reglas_preguntas
).pack(pady=20)

frame_reglas_info.pack(fill="both", expand=True)

# Preguntas
Label(
    frame_reglas_preguntas, 
    text="¿Cuál es el porcentaje mínimo de asistencia?", 
    fg="white", bg="#0f172a"
).pack()

entrada_r1 = Entry(frame_reglas_preguntas)
entrada_r1.pack()

Label(
    frame_reglas_preguntas, 
    text="¿Se permite el plagio?", 
    fg="white", 
    bg="#0f172a"
).pack()

entrada_r2 = Entry(frame_reglas_preguntas)
entrada_r2.pack()

# CHECKBOX REGLAS 
check_reglas = IntVar()

checkbox_reglas = Checkbutton(
    frame_reglas_preguntas,
    text="Me comprometo a cumplir las reglas",
    variable=check_reglas,
    bg="#0f172a",
    fg="white",
    selectcolor="#0f172a"
)

checkbox_reglas.pack(pady=10) 

# Verificación reglas
def verificar_reglas():
    if logicaJuego.validar_reglas(entrada_r1.get(), entrada_r2.get()):
        if check_reglas.get() == 1:
            messagebox.showinfo("Correcto", "Reglas superadas")
            mostrar_frame(frame_notas)
        else:
            messagebox.showwarning("Atención", "Debes marcar el compromiso")
    else:
        messagebox.showerror("Error", "Respuestas incorrectas")

Button(frame_reglas_preguntas, text="Verificar", command=verificar_reglas).pack(pady=10)

#Notas
frame_notas = Frame(ventana, bg="#0f172a")

frame_notas_info = Frame(frame_notas, bg="#0f172a")
frame_notas_preguntas = Frame(frame_notas, bg="#0f172a")

Label(frame_notas_info, text=" Oráculo de las Notas", fg="white", bg="#0f172a").pack(pady=10)

Label( frame_notas_info, 
      text="50% proyectos1er \n" 
      "- Conocimiento: 40% \n" 
      "- Desempeño: 20%\n" 
      "- Producto: 30%\n" 
      "- Proyecto: 10%\n" 
      " 2do parcial: \n" 
      "- Conocimiento: 40%\n" 
      "- Desempeño: 20%\n" 
      "- Producto: 30%\n" 
      "- Proyecto: 10%\n" 
      "3er parcial:\n" 
      "- Conocimiento: 10% \n" 
      "- Desempeño: 10%\n" 
      "- Producto: 30%\n" 
      "- Proyecto: 50%\n", fg="lightgreen", bg="#0f172a" 
).pack()

def ir_notas_preguntas():
    frame_notas_info.pack_forget()
    frame_notas_preguntas.pack(fill="both", expand=True)

Button(
    frame_notas_info, 
    text="Ir a preguntas", 
    command=ir_notas_preguntas
).pack(pady=20)

frame_notas_info.pack(fill="both", expand=True)

Label(
    frame_notas_preguntas, 
    text="¿Cuanto vale el proyecto 1er parcial?",
    fg="white", bg="#0f172a"
).pack()
entrada_n1 = Entry(frame_notas_preguntas)
entrada_n1.pack()

Label(
    frame_notas_preguntas, 
    text="¿Cuanto vale el proyecto 3er parcial?",
    fg="white", 
    bg="#0f172a"
).pack()

entrada_n2 = Entry(frame_notas_preguntas)
entrada_n2.pack()

# Check de notas
check_notas = IntVar()

checkbox_notas = Checkbutton(
    frame_notas_preguntas,
    text="Me comprometo con mis calificaciones",
    variable=check_notas,
    bg="#0f172a",
    fg="white",
    selectcolor="#0f172a"
)

checkbox_notas.pack(pady=10)

def verificar_notas():
    if logicaJuego.validar_notas(entrada_n1.get(), entrada_n2.get()):
        if check_notas.get() == 1:
            messagebox.showinfo("Correcto", "Notas superadas")
            mostrar_frame(frame_skills)
        else:
            messagebox.showwarning("Atención", "Debes marcar el compromiso")
    else:
        messagebox.showerror("Error", "Respuestas incorrectas")

Button(frame_notas_preguntas, text="Verificar", command=verificar_notas).pack(pady=10)

#Skills
frame_skills = Frame(ventana, bg="#0f172a")

frame_skills_info = Frame(frame_skills, bg="#0f172a")
frame_skills_preguntas = Frame(frame_skills, bg="#0f172a")

Label(
    frame_skills_info, 
    text=" Skills a desbloquear", 
    fg="white", 
    bg="#0f172a"
).pack(pady=10)

Label( frame_skills_info, 
      text=" SKILLS A DESBLOQUEAR \n\n"
      "Objetivo:\n" "Desarrollará aplicaciones móviles mediante lenguajes de programación,\n" 
      "entornos de desarrollo, diseño de interfaces de usuario, arquitecturas,\n" 
      "patrones de diseño y herramientas de programación móvil\n" 
      "1. Aprender fundamentos de apps móviles\n" 
      "2. Diseñar interfaces (UI)\n" 
      "3. Programar funcionalidades\n" 
      "4. Publicar tu app\n\n", 
      fg="lightgreen", 
      bg="#0f172a", 
).pack()

def ir_skills_preguntas():
    frame_skills_info.pack_forget()
    frame_skills_preguntas.pack(fill="both", expand=True)

Button(frame_skills_info, text="Ir a preguntas", command=ir_skills_preguntas).pack(pady=20)
frame_skills_info.pack(fill="both", expand=True)

Label(frame_skills_preguntas, text="¿Objetivo?", fg="white", bg="#0f172a").pack()
entrada_s1 = Entry(frame_skills_preguntas)
entrada_s1.pack()

Label(frame_skills_preguntas, text="¿Qué crearás?", fg="white", bg="#0f172a").pack()
entrada_s2 = Entry(frame_skills_preguntas)
entrada_s2.pack()

# ================== CHECKBOX SKILLS ==================
check_skills = IntVar()

checkbox_skills = Checkbutton(
    frame_skills_preguntas,
    text="Me comprometo a desarrollar mis habilidades",
    variable=check_skills,
    bg="#0f172a",
    fg="white",
    selectcolor="#0f172a"
)

checkbox_skills.pack(pady=10)

def verificar_skills():
    if logicaJuego.validar_skills(entrada_s1.get(), entrada_s2.get()):
        if check_skills.get() == 1:
            messagebox.showinfo("Correcto", "Skills superadas")
            mostrar_frame(frame_linea)
        else:
            messagebox.showwarning("Atención", "Debes marcar el compromiso")
    else:
        messagebox.showerror("Error", "Respuestas incorrectas")

Button(frame_skills_preguntas, text="Verificar", command=verificar_skills).pack(pady=10)

# ================== LINEA ==================
frame_linea = Frame(ventana, bg="#0f172a")

frame_linea_info = Frame(frame_linea, bg="#0f172a")
frame_linea_preguntas = Frame(frame_linea, bg="#0f172a")

Label(frame_linea_info, text=" Línea del Tiempo", fg="white", bg="#0f172a").pack(pady=10)

Label(frame_linea_info,
      text="Fechas importantes...",
      fg="lightgreen",
      bg="#0f172a").pack()

def ir_linea_preguntas():
    frame_linea_info.pack_forget()
    frame_linea_preguntas.pack(fill="both", expand=True)

Button(frame_linea_info, text="Ir a preguntas", command=ir_linea_preguntas).pack(pady=20)
frame_linea_info.pack(fill="both", expand=True)

Label(frame_linea_preguntas, text="¿Final?", fg="white", bg="#0f172a").pack()
entrada_l1 = Entry(frame_linea_preguntas)
entrada_l1.pack()

Label(frame_linea_preguntas, text="¿Segundo parcial?", fg="white", bg="#0f172a").pack()
entrada_l2 = Entry(frame_linea_preguntas)
entrada_l2.pack()

# ================== CHECKBOX LINEA ==================
check_linea = IntVar()

checkbox_linea = Checkbutton(
    frame_linea_preguntas,
    text="Confirmo mi compromiso final",
    variable=check_linea,
    bg="#0f172a",
    fg="white",
    selectcolor="#0f172a"
)

checkbox_linea.pack(pady=10)

def verificar_linea():
    if logicaJuego.validar_fechas(entrada_l1.get(), entrada_l2.get()):
        if check_linea.get() == 1:
            messagebox.showinfo("¡Has sobrevivido!", "Felicidades")
        else:
            messagebox.showwarning("Atención", "Debes confirmar el compromiso")
    else:
        messagebox.showerror("Error", "Fechas incorrectas")

Button(frame_linea_preguntas, text="Finalizar", command=verificar_linea).pack(pady=10)

# ================== FRAMES ==================
frames = [frame_inicio, frame_reglas, frame_notas, frame_skills, frame_linea]

frame_inicio.pack(fill="both", expand=True)

ventana.mainloop()