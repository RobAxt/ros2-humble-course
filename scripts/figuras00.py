"""Regenerá las figuras conceptuales y los modelos de la clase 00."""
from html import escape
from pathlib import Path
from math import cos, sin, pi
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

DESTINO = Path(__file__).resolve().parents[1] / "docs/figuras"
AZUL, VERDE, OCRE = "#16466b", "#006b61", "#a53e0e"
CLARO = "#e5f3f0"
plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "clase00",
                     "font.size": 13, "text.color": AZUL, "axes.labelcolor": AZUL})


class Dibujo:
    def __init__(self, alto, titulo):
        self.partes = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {alto}" '
                       f'width="900" height="{alto}" role="img"><title>{escape(titulo)}</title>',
                       '<rect width="100%" height="100%" fill="white"/>']
        for c in (AZUL, VERDE, OCRE):
            self.partes.append(f'<defs><marker id="m{c[1:]}" markerWidth="6" markerHeight="6" '
                               'refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" '
                               f'fill="{c}"/></marker></defs>')

    def texto(self, x, y, texto, c=AZUL, tam=20):
        self.partes.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="DejaVu Sans,sans-serif" '
                           f'font-size="{tam}" text-anchor="middle">{escape(texto)}</text>')

    def linea(self, camino, c=AZUL, flecha=True):
        fin = f' marker-end="url(#m{c[1:]})"' if flecha else ''
        self.partes.append(f'<path d="{camino}" fill="none" stroke="{c}" stroke-width="3"{fin}/>')

    def caja(self, x, y, ancho, texto, fondo=CLARO):
        self.partes.append(f'<rect x="{x-ancho/2}" y="{y-23}" width="{ancho}" height="46" '
                           f'rx="9" fill="{fondo}" stroke="{VERDE}" stroke-width="2"/>')
        self.texto(x, y+6, texto, tam=18)

    def rueda(self, x, y, r):
        self.partes.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{AZUL}"/>'
                           f'<circle cx="{x}" cy="{y}" r="{r*.68}" fill="white"/>')
        self.linea(f'M{x} {y}v{r}', OCRE, False)

    def robot(self, x, y):
        self.caja(x, y, 100, "→")
        for dx in (-29, 29):
            self.rueda(x+dx, y+22, 14)

    def guardar(self, nombre):
        (DESTINO / f"00-{nombre}.svg").write_text("\n".join(self.partes+["</svg>", ""]))


def movimiento():
    d = Dibujo(180, "Desplazamiento pedido del centro")
    d.robot(120, 67)
    d.linea("M40 105H860", AZUL, False)
    d.linea("M120 105V128M780 42V128", OCRE, False)
    d.linea("M182 68H776", VERDE)
    d.texto(460, 46, "Trayectoria prevista · 3 m", VERDE)
    d.texto(120, 155, "Inicio · 0 m")
    d.texto(780, 155, "Meta · 3 m", OCRE)
    d.guardar("meta")

    d = Dibujo(282, "Una vuelta sin patinar")
    d.rueda(170, 123, 90)
    d.linea("M170 123H259", OCRE)
    d.texto(203, 109, "5 cm", OCRE, 16)
    d.linea("M64 120A106 106 0 0 1 276 120", VERDE)
    d.linea("M355 168H300L170 123")
    d.texto(449, 175, "Encoder en el eje")
    d.texto(545, 69, "1 vuelta · 1.000 cuentas", VERDE)
    d.linea(f"M170 215H{170+180*pi}", VERDE)
    d.texto(452, 253, "π × 0,10 m ≈ 0,314159 m")
    d.guardar("rueda")

    d = Dibujo(330, "Igual giro, distinto avance")
    for i, (nombre, valor) in enumerate([("Rodadura ideal", 3), ("Deslizamiento parcial", 1.5),
                                          ("Giro sin traslación", 0)]):
        y = 70+95*i
        d.texto(132, y+7, nombre)
        d.rueda(300, y, 29)
        d.linea(f"M264 {y}a36 36 0 0 1 72 0", OCRE)
        d.linea(f"M265 {y+31}H850", AZUL, False)
        if valor:
            d.linea(f"M345 {y}h{valor*150}", VERDE)
        d.texto(393+valor*150, y+7, f"{valor:g} m".replace(".", ","), VERDE)
    d.guardar("patinaje")

    d = Dibujo(300, "Dos escenarios compatibles")
    for x, titulo in [(225, "Rodadura · 1 m/s"), (675, "Retenido · 0 m/s")]:
        d.texto(x, 40, titulo)
        d.robot(x, 105)
        d.linea(f"M{x-130} 142h260", AZUL, False)
        d.texto(x, 184, "Cada rueda · 1 m/s", VERDE)
        d.texto(x, 218, "aₓ = aᵧ = 0 m/s²")
        d.texto(x, 252, "Giro z = 0 rad/s")
    d.linea("M286 105H365", VERDE)
    d.linea("M625 105H568M568 75V140", OCRE, False)
    d.guardar("historias")

    d = Dibujo(360, "Alcance desde el frente del robot hasta la pared")
    d.linea("M800 40V342", AZUL, False)
    d.texto(800, 28, "Pared fija")
    for i in range(4):
        y, x = 65+78*i, 200+96*i
        d.robot(x-50, y)
        d.texto(43, y+6, f"{i} s")
        d.linea(f"M{x} {y}H798", OCRE)
        d.texto((x+800)/2, y-10, f"{5-.8*i:.2f} m".replace(".", ","), OCRE)
    d.guardar("pared")

    d = Dibujo(225, "Ejemplo de sobrepaso")
    for x, texto in [(80, "Meta"), (288, "Detección"), (808, "Reposo")]:
        d.linea(f"M{x} 60V163", AZUL, False)
        d.texto(x, 43, texto)
        d.texto(x, 195, f"{3+(x-80)/2600:.2f} m".replace(".", ","))
    d.linea("M82 120H284", OCRE)
    d.linea("M290 120H805", VERDE)
    d.texto(184, 99, "Espera · 8 cm", OCRE)
    d.texto(548, 99, "Frenado · 20 cm", VERDE)
    d.guardar("freno")


def ejes():
    d = Dibujo(410, "Marco del robot y rotaciones positivas")
    # Proyección oblicua. El arco alrededor de x va de y a z, y así cíclicamente.
    base = np.array([[-1, .36], [.8, .52], [0, -1.]])
    centro = np.array([430, 230])
    def punto(v):
        return f"{v[0]:.2f} {v[1]:.2f}"
    esquinas = [centro + i*base[0]+j*base[1] for i,j in
                [(-97,-62), (97,-62), (97,62), (-97,62)]]
    d.linea("M"+"L".join(map(punto, esquinas))+"Z", AZUL, False)
    for i, (largo, etiqueta, x, y) in enumerate([
            (298, "x · adelante · roll", 149, 376),
            (293, "y · izquierda · pitch", 740, 399),
            (200, "z · arriba · yaw", 564, 32)]):
        d.linea("M430 230L"+punto(centro+largo*base[i]), VERDE)
        curva = [centro+.74*largo*base[i]+31*(cos(t)*base[(i+1)%3]+sin(t)*base[(i+2)%3])
                 for t in np.linspace(0, 1.55*pi, 55)]
        d.linea("M"+"L".join(map(punto, curva)), OCRE)
        d.texto(x, y-4, etiqueta)
    d.guardar("imu")


def bloques():
    d = Dibujo(180, "Fusión de mediciones")
    d.caja(99, 48, 154, "Encoder")
    d.caja(99, 132, 154, "IMU")
    d.linea("M176 48H265V76H345")
    d.linea("M176 132H265V104H345")
    d.caja(430, 90, 166, "Estimador")
    d.linea("M513 90H590")
    d.caja(738, 90, 288, "Posición, velocidad y rumbo")
    d.guardar("fusion")

    d = Dibujo(470, "Comparación de lazos de control")
    for y, titulo in [(109, "Abierto · plan temporal"), (305, "Cerrado · decisión por error")]:
        d.texto(180, y-72, titulo, VERDE)
        for x, ancho, nombre in [(90,145,"Referencia"), (390,142,"Controlador"),
                                 (572,122,"Actuador"), (742,110,"Planta")]:
            d.caja(x,y,ancho,nombre)
        d.linea(f"M461 {y}H508")
        d.linea(f"M633 {y}H684")
        d.linea(f"M797 {y}H880")
        d.texto(850,y-17,"x",tam=18)
        d.texto(742,y-68,"Perturbación",OCRE)
        d.linea(f"M742 {y-58}V{y-26}",OCRE)
    d.linea("M163 109H316")
    d.caja(221,305,54,"Σ","white")
    d.linea("M163 305H191")
    d.texto(179,289,"+")
    d.linea("M248 305H316")
    d.texto(283,291,"Error",tam=17)
    d.linea("M839 305V411H635",VERDE)
    d.caja(528,411,208,"Sensor y estimador")
    d.linea("M424 411H221V331",VERDE)
    d.texto(198,352,"−",VERDE,26)
    d.texto(326,441,"Realimentación",VERDE)
    d.guardar("lazos")

    d = Dibujo(505, "Grafo hipotético de ROS 2")
    for y, fuente, canal in [(49,"Encoders","/wheel/odometry"),(139,"IMU","/imu/data"),(229,"LiDAR","/scan")]:
        d.caja(75,y,126,fuente)
        d.texto(245,y-9,canal,tam=17)
        if y == 139:
            d.linea("M138 139H382")
        else:
            d.linea(f"M138 {y}H457V{113 if y < 139 else 165}")
    d.caja(457,139,144,"Estimador")
    d.linea("M529 139H710")
    d.texto(615,127,"/odom")
    d.caja(793,139,160,"Controlador")
    d.linea("M793 162V281")
    d.texto(727,218,"/cmd_vel",tam=17)
    d.caja(793,307,160,"Motores")
    d.linea("M560 139V307H534")
    d.caja(457,307,146,"Supervisor")
    d.linea("M457 330V432",OCRE)
    d.texto(362,393,"/diagnostics",OCRE)
    d.caja(457,458,252,"Registro y visualización")
    d.linea("M560 307V411H532V432")
    d.linea("M793 248H610V458H586")
    d.guardar("ros")

    d = Dibujo(142, "Grafo mínimo para observar TurtleSim")
    for x, nombre in [(94,"/teleop_turtle"),(480,"/turtlesim"),(806,"/lector_pose")]:
        d.caja(x,80,158,nombre)
    for x, fin, topico, tipo in [(173,398,"/turtle1/cmd_vel","Twist"),(559,724,"/turtle1/pose","Pose")]:
        d.linea(f"M{x} 80H{fin}")
        d.texto((x+fin)/2,57,topico,tam=17)
        d.texto((x+fin)/2,113,tipo,VERDE)
    d.guardar("tortuga")


def exportar(fig, nombre):
    ruta = DESTINO / f"00-{nombre}.svg"
    fig.savefig(ruta, metadata={"Date": None})
    plt.close(fig)
    ruta.write_text("\n".join(l.rstrip() for l in ruta.read_text().splitlines())+"\n")


def paneles(n, alto):
    fig, axs = plt.subplots(n, 1, figsize=(10, alto), sharex=True, constrained_layout=True)
    for ax in axs:
        ax.grid(alpha=.22)
        ax.spines[['top','right']].set_visible(False)
    return fig, axs


def curvas():
    for arranque in (False, True):
        fig, axs = paneles(3, 6)
        t = np.linspace(0, 3 if arranque else 600, 3001)
        if arranque:
            series = [np.where(t < .2, 4, 0), np.minimum(4*t,.8),
                      np.where(t < .2, 2*t*t,.08+.8*(t-.2))]
            fig.suptitle("Modelo de arranque · franja de 200 ms")
        else:
            series = [np.full_like(t,.01), .01*t, .005*t*t]
            fig.suptitle("Error estimado con el robot inmóvil · modelo sin corrección")
        for ax, y, etiqueta, color in zip(axs, series, ["a (m/s²)", "v (m/s)", "x (m)"],
                                         [OCRE, VERDE, AZUL]):
            if arranque:
                ax.axvspan(0, .2, color="#fee3ba")
            ax.step(t, y, where="post", color=color, lw=2.5)
            ax.set(xlim=(0,t[-1]), ylabel=etiqueta, ylim=(-.06*max(y),1.12*max(y)))
        axs[-1].set_xlabel("Tiempo (s)")
        exportar(fig, "arranque" if arranque else "deriva")

    fig, axs = paneles(5, 7)
    fig.suptitle("Arranque · línea = señal ideal   /   círculos = lecturas instantáneas")
    for ax, f in zip(axs, [1,5,10,50,100]):
        ax.plot([-35,0,0,200,200,420],[0,0,4,4,0,0],color=OCRE,lw=2)
        # 0⁻ se dibuja sobre el borde inicial. Para las otras tasas, fase de medio período.
        t = np.array([0.]) if f == 1 else np.arange(500/f,420,1000/f)
        ax.scatter(t, np.where((t>0)&(t<200),4,0), color=AZUL, s=49, zorder=4)
        ax.set(yticks=[0,4],ylim=(-1,5),xlim=(-35,420),ylabel=f"{f} Hz")
    axs[0].text(25,1,"0⁻ · próxima lectura a 1 s",fontsize=11)
    fig.supylabel("Aceleración (m/s²)")
    axs[-1].set_xlabel("Tiempo (ms) · detalle del arranque")
    exportar(fig, "muestreo")

    tiempos_imu()


def tiempos_imu():
    """Un segundo de actividad, con un detalle de los primeros 240 ms."""
    # El sensor ya funciona antes de arrancar. Se envía una de cada dos
    # muestras, con 2 ms para publicar y otros 2 ms para entregar.
    medidas = np.arange(-15, 1000, 10)
    enviadas = medidas[::2]
    recibidas = enviadas + 4
    consultas = np.array([0, 1000])  # 0 representa el límite izquierdo 0⁻.
    usadas = enviadas[np.searchsorted(recibidas, consultas) - 1]
    filas = [
        ("Adquisición · 100 Hz", medidas, medidas),
        ("Publicación · 50 Hz", enviadas + 2, enviadas),
        ("Recepción · 50 Hz", recibidas, enviadas),
        ("Última muestra · 1 Hz", consultas, usadas),
    ]

    fig, axs = plt.subplots(2, 1, figsize=(11, 6.4), constrained_layout=True)
    fig.suptitle("¿Qué pasó con el arranque?  ·  Aceleración horizontal", color=AZUL)
    for ax, fin, paso, titulo in [
        (axs[0], 1000, 200, "Primer segundo  ·  franja de aceleración de 200 ms"),
        (axs[1], 240, 40, "Detalle del arranque  ·  misma escala de tiempo en las cuatro filas"),
    ]:
        ax.axvspan(0, 200, color="#fee3ba")
        for y, (_, eventos, origen) in zip(range(3, -1, -1), filas):
            ax.axhline(y, color=AZUL, alpha=.35, lw=1)
            # El color depende del instante de adquisición, aun al procesar.
            pulso = (origen >= 0) & (origen < 200)
            for mask, color, marca in [(pulso, OCRE, "o"), (~pulso, VERDE, "|")]:
                t = eventos[mask & (eventos >= 0) & (eventos <= fin)]
                ax.scatter(t, np.full_like(t, y), marker=marca,
                           s=25 if marca == "o" else 128, color=color, zorder=3)
        for t in consultas[consultas <= fin]:
            ax.text(t, -.34, "0 m/s²", color=VERDE, ha="center", va="center", fontsize=11)
        ticks = list(range(0, fin + 1, paso))
        ax.set(yticks=range(3, -1, -1), yticklabels=[f[0] for f in filas],
               xticks=ticks, xticklabels=["0⁻"] + [str(t) for t in ticks[1:]],
               xlim=(-fin*.05, fin*1.05), ylim=(-.64, 3.5), xlabel="Tiempo (ms)")
        ax.set_title(titulo, fontsize=13, loc="left", color=AZUL)
        ax.grid(axis="x", alpha=.22)
        ax.spines[["top", "left", "right"]].set_visible(False)
        ax.tick_params(axis="y", length=0, colors=AZUL)
    axs[0].text(500, .12, "Sin consultas durante el arranque", ha="center", color=AZUL)
    axs[1].scatter([], [], marker="o", color=OCRE, label="Muestra de 4 m/s²")
    axs[1].scatter([], [], marker="|", s=128, color=VERDE, label="Muestra de 0 m/s²")
    axs[1].legend(loc="upper center", bbox_to_anchor=(.5, -.21), ncol=2, frameon=False)
    exportar(fig, "tiempos")


def grafico(titulo, x, y, alto=4):
    fig, ax = plt.subplots(figsize=(10, alto), constrained_layout=True)
    ax.set(title=titulo, xlabel=x, ylabel=y)
    ax.grid(alpha=.22)
    return fig, ax


def control_digital():
    fig, ax = grafico("Desaceleración de 2,5 m/s² · demora de 100 ms",
                      "Velocidad inicial (m/s)", "Distancia (cm)")
    v = np.linspace(0, 1, 101)
    freno, espera = 100*v**2/5, 10*v
    for serie, estilo, color, texto in [(freno, "--", VERDE, "Frenado"),
                                        (espera, ":", OCRE, "Demora"),
                                        (freno+espera, "-", AZUL, "Total")]:
        ax.plot(v, serie, estilo, lw=3, color=color, label=texto)
    ax.legend()
    exportar(fig, "velocidad")

    fig, axs = paneles(2, 5)
    t = np.linspace(0, 6, 601)
    fig.suptitle("Aproximación continua · Kp = 1 s⁻¹")
    for ax, alto in zip(axs, [1.05, .065]):
        ax.plot(t, np.exp(-t), color=AZUL, lw=2.5, label="Error")
        ax.axhline(.02, color=OCRE, ls="--", label="Tolerancia")
        ax.axvline(np.log(50), color=VERDE, ls=":", lw=2)
        ax.set(ylabel="Error (m)", ylim=(0, alto))
    axs[0].legend()
    axs[1].text(4.05, .045, "3,912 s", color=VERDE)
    axs[1].set_xlabel("Tiempo (s) · detalle vertical en el segundo panel")
    exportar(fig, "exponencial")

    fig, axs = paneles(2, 5)
    k = np.arange(7)
    for ax, serie, nombre in zip(axs, [3-.9**k, .9**k], ["Posición (m)", "Error (m)"]):
        ax.scatter(k, serie, color=AZUL, s=70)
        ax.set(ylabel=nombre, ylim=(0, 3.25) if ax is axs[0] else (0, 1.1))
    axs[0].axhline(3, color=OCRE, ls="--", label="Meta")
    axs[0].legend(loc="lower right")
    axs[1].set_xlabel("Actualización k · 100 ms por paso")
    exportar(fig, "pasos")

    fig, axs = plt.subplots(4, 2, figsize=(10, 10), constrained_layout=True)
    fig.suptitle("Error en metros · cada punto es una actualización")
    for ax, a in zip(axs.flat, (1.5, 1., .5, 0., -.5, -1., -2.)):
        ax.axhline(0, color=AZUL, lw=1)
        ax.grid(alpha=.2)
        ax.scatter(k, a**k, s=48, color=VERDE if abs(a) < 1 else OCRE)
        ax.set(title=f"a = {a:g}".replace(".", ","), xticks=k,
               ylim=(-1.2, 1.2) if abs(a) <= 1 else None)
    axs[-1,-1].axis("off")
    axs[-1,-1].text(.08,.4,"Verde · converge a cero\nNaranja · no converge a cero\n\nRevisá la escala para |a| > 1.")
    fig.supxlabel("Índice de actualización k")
    exportar(fig, "regimenes")

    fig, ax = grafico("Plano Z · factores reales", "Parte real", "Parte imaginaria", 5)
    ax.add_patch(plt.Circle((0, 0), 1, facecolor=CLARO, ec=VERDE, fill=True, alpha=.85))
    ax.axhline(0, color=AZUL, lw=.8)
    for a in (-2., -1., -.5, 0., .5, 1., 1.5):
        ax.scatter(a, 0, s=70, color=VERDE if abs(a)<1 else OCRE, zorder=4)
    ax.set(xlim=(-2.25, 2), ylim=(-1.2, 1.2), aspect="equal")
    ax.text(0, .45, "|z| < 1", ha="center", color=VERDE)
    exportar(fig, "polos")

    fig, axs = paneles(2, 5)
    ms = np.array([100,100,160,100,100])
    indices = np.arange(1,6)
    axs[0].bar(indices, ms, color=[AZUL, AZUL, OCRE, AZUL, AZUL])
    axs[0].set(ylabel="Período (ms)", title="Kp = 15 s⁻¹ · atraso en el tercer paso")
    axs[1].axhline(0, color=AZUL, lw=1)
    axs[1].scatter(np.arange(6), np.r_[1, np.cumprod(1-15*ms/1000)], color=VERDE, s=70)
    axs[1].set(xlabel="Paso completado · 0 indica el estado inicial", ylabel="Error (m)")
    exportar(fig, "jitter")


def instrumentacion():
    fig, ax = grafico("Muestras sincronizadas · modelo con patinaje temporal",
                      "Tiempo (ms)", "Residuo (m)")
    t = np.arange(0, 701, 100)
    rueda = 1+t/1000
    alcance = np.array([4,3.9,3.8,3.8,3.8,3.8,3.7,3.6])
    r = (rueda-rueda[0])+(alcance-alcance[0])
    ax.plot(t, r, "o-", color=AZUL, label="Acumulado", lw=2)
    ax.plot(t[1:], np.diff(r), "s--", color=OCRE, label="Por intervalo", lw=2)
    ax.axvspan(500,700,color=CLARO, zorder=-1)
    ax.text(600,.16,"Adherencia\nrecuperada",ha="center",color=VERDE)
    ax.legend()
    exportar(fig, "residuos")

    fig, ax = grafico("Simulación · a = −2 m/s² durante 0,5 s", "Tiempo (s)", "Velocidad (m/s)")
    t = np.linspace(0,.5,101)
    ax.axhline(0, color=AZUL, lw=.8)
    for v,c,estilo in zip([.8,1.,1.2],[OCRE,AZUL,VERDE],["--","-",":"]):
        ax.plot(t,v-2*t,estilo,lw=3,color=c,label=f"Inicio a {v:g} m/s".replace(".",","))
    ax.legend()
    exportar(fig,"transitorio")

    fig, ax = grafico("Silencio entre recepciones · límite de edad ilustrativo de 150 ms",
                      "Tiempo (ms)", "", 4)
    lecturas = [0,100,400,500]
    for fila in [3,2]:
        ax.scatter(lecturas,[fila]*4,s=70,color=AZUL)
    reloj = np.arange(0,501,100)
    ax.scatter(reloj,np.ones(6),s=70,color=VERDE)
    ax.scatter(reloj,np.zeros(6),s=70,color=VERDE)
    ax.scatter(300,0,marker="X",s=180,color=OCRE,label="Dato viejo",zorder=5)
    ax.set(yticks=range(4),yticklabels=["C · verifica edad","B · temporizador",
                                         "A · callback","Medición"],ylim=(-.6,3.5))
    ax.legend(loc="center")
    exportar(fig, "eventos")

    fig, ax = grafico("Una espera del LiDAR de 100 ms en el único hilo",
                      "Tiempo desde el inicio de la espera (ms)", "", 3.3)
    ax.broken_barh([(0,100)],(1.8,.4),facecolors=OCRE)
    for fila,paso in [(1,5),(0,50)]:
        for j in range(0,100,paso):
            ax.broken_barh([(j,paso)],(fila-.2,.4),facecolors=VERDE if fila else AZUL,
                           edgecolors="white",lw=2)
    ax.set(yticks=[0,1,2],yticklabels=["Control · 20 Hz","IMU · 200 Hz","Bloqueo"],
           xticks=np.arange(0,101,10),ylim=(-.5,2.5))
    exportar(fig, "bloqueo")

    d = Dibujo(335, "Marco fijo y alcance decreciente")
    d.linea("M755 40V265", AZUL, False)
    d.texto(755,27,"Pared · x = 5 m")
    for x,y,etiqueta,distancia in [(235,87,"Inicio · 1 m","4 m"),(261,204,"Final · 1,2 m","3,8 m")]:
        d.robot(x-50,y)
        d.texto(x-52,y-36,etiqueta)
        d.linea(f"M{x} {y}H752", OCRE)
        d.texto(520,y-12,"Alcance · "+distancia,OCRE)
    d.linea("M105 275H850",VERDE)
    for i in range(6):
        x = 105+130*i
        d.linea(f"M{x} 270v10",VERDE,False)
        d.texto(x,309,str(i))
    d.texto(842,308,"+x (m)",VERDE)
    d.guardar("signos")


def redes():
    d = Dibujo(378,"Una sola salida hacia los motores")
    for x,y,w,n in [(115,120,190,"Entrada válida"),(420,120,216,"Último estado"),
                     (420,43,216,"Temporizador"),(738,120,235,"Controlador"),
                     (420,236,216,"Watchdog"),(738,236,235,"Árbitro"),
                     (738,334,295,"Protección local y motor")]:
        d.caja(x,y,w,n)
    d.linea("M210 120H309")
    d.linea("M528 120H618")
    d.linea("M528 43H738V93")
    d.linea("M115 143V236H309")
    d.linea("M738 143V210")
    d.texto(804,181,"Orden")
    d.linea("M528 236H618",OCRE)
    d.texto(573,222,"Parada",OCRE,17)
    d.linea("M738 259V308")
    d.texto(310,338,"Solo el árbitro selecciona la orden final.",VERDE,18)
    d.guardar("vigilancia")

    d = Dibujo(500,"La misma temperatura hacia tres consumidores")
    for y,titulo in [(130,"MQTT · tópico planta/temperatura"),(380,"ROS 2 sobre DDS · tópico /temperatura")]:
        d.texto(450,y-100,titulo,VERDE)
        d.caja(120,y,192,"Publicador")
        for dy,n in [(-64,"Control"),(0,"Vista"),(64,"Registro")]:
            d.caja(770,y+dy,192,n)
            d.linea(f"M{540 if y==130 else 216} {y+dy//5}L671 {y+dy}")
    d.caja(445,130,190,"Broker")
    d.linea("M216 130H347")
    d.texto(450,479,"Solo se muestran datos de aplicación.",tam=17)
    d.guardar("mqtt")

    d = Dibujo(482,"Descubrimiento SIMPLE entre dos equipos")
    for x,letra in [(144,"A"),(756,"B")]:
        d.caja(x,43,248,"Participante "+letra)
        d.linea(f"M{x} 67V460",AZUL,False)
    for i,etiqueta in enumerate(["SPDP · anuncio de A al grupo","SPDP · información de B",
                                  "SEDP · escritor y perfil ofrecido","SEDP · lector y perfil solicitado",
                                  "Datos · muestra de temperatura"]):
        y = 128+79*i
        c = VERDE if i==4 else AZUL
        d.texto(450,y-12,etiqueta,c)
        d.linea(f"M756 {y}H147" if i%2 else f"M144 {y}H753",c)
    d.texto(450,397,"Coinciden tópico, tipo y QoS compatibles",OCRE,17)
    d.texto(65,275,"Tiempo",tam=17)
    d.linea("M65 292V371")
    d.guardar("dds")

    d = Dibujo(412,"Producción y simulación en redes independientes")
    d.texto(450,36,"Red de producción · dominio compartido",VERDE)
    for y,n,p in [(95,"Robot móvil","/movil"),(168,"Cuadrúpedo","/cuadrupedo"),
                  (241,"Humanoide","/humanoide")]:
        d.caja(118,y,191,n)
        d.texto(402,y-15,p+"/diagnostics",tam=17)
        d.linea(f"M214 {y}H574L635 {168+(y-168)//5}")
    d.caja(756,168,236,"Supervisor central")
    d.linea("M30 285H870",OCRE,False)
    d.texto(450,324,"Red de laboratorio · simulación independiente",OCRE)
    d.caja(217,373,264,"Control simulado")
    d.caja(702,373,264,"Robot simulado")
    d.linea("M349 373H567")
    d.texto(458,360,"/sim/cmd_vel",tam=17)
    d.guardar("flota")


if __name__ == "__main__":
    movimiento()
    ejes()
    bloques()
    curvas()
    control_digital()
    instrumentacion()
    redes()
