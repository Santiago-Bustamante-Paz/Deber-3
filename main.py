import matplotlib.pyplot as plt

def ingresar_datos():
    materias=[]
    notas=[]

    print("Ingresa tus materias y notas")
    print("Escribe 'listo' cuando termines.\n")

    while True:
        materia = input("Nombre de la próxima materia o 'listo' para terminar: ").strip()
        if materia.lower()=="listo":
            if len(materias)<2:
                print("Ingresa al menos 2 materias.\n")
                continue
            break
        if not materia:
            print("El nombre no puede estar vacío.\n")
            continue

        try:
            nota=float(input(f"Nota de '{materia}' (0-100): "))
            if nota<0 or nota>100:
                print("La nota debe estar entre 0 y 100.\n")
                continue
            materias.append(materia)
            notas.append(nota)
            print(f"'{materia}' agregada con nota {nota}\n")
        except ValueError:
            print("Ingresa un valor válido.\n")

    return materias, notas

def mostrar_resumen(materias, notas):
    print("Resumen de notas")
    for m,n in zip(materias,notas):
        estado="Aprobado" if n>=71 else "Reprobado"
        print(f"  {m:<20} {n:.2f}  {estado}")
    print(f"  Promedio:   {sum(notas)/len(notas):.2f}")
    print(f"  Nota más alta:  {max(notas):.2f} ({materias[notas.index(max(notas))]})")
    print(f"  Nota más baja:  {min(notas):.2f} ({materias[notas.index(min(notas))]})")

def graficar(materias, notas):
    colores=["#4CAF50" if n>=71 else "#F44336" for n in notas]
    fig, ax=plt.subplots(figsize=(10,6))
    barras=ax.bar(materias,notas,color=colores,edgecolor="black",width=0.5)
    for barra, nota in zip(barras,notas):
        ax.text(
            barra.get_x() + barra.get_width() / 2,
            barra.get_height() + 0.15,
            f"{nota:.1f}",
            ha="center",
            va="bottom",
            fontweight="bold",
            fontsize=11,
        )
        ax.axhline(y=70, color="orange", linestyle="--", linewidth=1.5, label="Nota mínima (70.0)")
 
    ax.set_title("Notas por Materia", fontsize=16, fontweight="bold", pad=15)
    ax.set_xlabel("Materias", fontsize=12)
    ax.set_ylabel("Nota (0 - 100)", fontsize=12)
    ax.set_ylim(0, 110)
    ax.legend()
    ax.tick_params(axis="x", rotation=15)
 
    plt.tight_layout()
    plt.savefig("grafica_notas.png", dpi=150)
    print("\n  Gráfica guardada como 'grafica_notas.png'")
    plt.show()

def main():
    materias,notas=ingresar_datos()
    mostrar_resumen(materias,notas)
    graficar(materias,notas)

if __name__=="__main__":
    main()