# -*- coding: utf-8 -*-
"""Pasa el informe, el PPT animado, el ensayo y la hoja de prueba a DOS participantes, con los datos del CSV de la hoja."""
R = r"D:\PruebasTareas\ihm_pa3"

def leer(p): return open(p, encoding="utf-8").read()
def guardar(p, s): open(p, "w", encoding="utf-8").write(s)
def rep(s, a, b, n=1):
    assert a in s, a[:70]
    return s.replace(a, b, n)

# ================= INFORME =================
p = R + r"\tools\build_informe.py"; s = leer(p)
s = rep(s, 'contraste = [l for l in', '''import csv
PRU = {r["codigo"]: r for r in csv.DictReader(open(IM("prueba", "pruebas_pa3.csv"), encoding="utf-8-sig"))}
C = lambda x: str(x).replace(".", ",")
T1, T2 = float(PRU["U1"]["tiempo_tarea_s"]), float(PRU["U2"]["tiempo_tarea_s"])
S1, S2 = float(PRU["U1"]["sus_puntaje"]), float(PRU["U2"]["sus_puntaje"])
TM, SM = round((T1 + T2) / 2, 1), round((S1 + S2) / 2, 1)
contraste = [l for l in''')

a = s.index("# ============ 6. VALIDACIÓN ============"); b = s.index("# ============ 7. CONCLUSIONES ============")
s6 = '''# ============ 6. VALIDACIÓN ============
H("6. Validación con usuarios")
P("Se probó el sistema publicado con dos personas a inicios de noviembre de 2026: una adulta con negocio propio (U1) y una estudiante con discapacidad auditiva real (U2). "
  "Las sesiones se grabaron, con el consentimiento verbal dado al inicio de cada una. El tiempo, los pasos, el SUS y la entrevista salen de la hoja de prueba que se llenó en cada sesión y se cotejaron con los videos.", "j")
H("6.1 Protocolo", 2)
tabla([["Fase", "Duración", "Qué se hace"],
       ["1. Bienvenida", "2 min", "Se explica que se evalúa el sistema, no a la persona, y se obtiene consentimiento"],
       ["2. Tarea principal", "5-10 min", "Registrar la venta de un producto y ver la ganancia (misma tarea del GOMS), sin ayuda"],
       ["3. Exploración libre", "3-5 min", "El participante navega y comenta lo que observa"],
       ["4. Entrevista", "5 min", "¿Qué fue lo más difícil? ¿Qué cambiarías? ¿Confiarías en este sistema?"],
       ["5. SUS", "2 min", "Cuestionario SUS de 10 preguntas"]], [3.4, 2.2, 10.4], 9.5)
P("U1 usó un celular y U2 una laptop, las dos con Chrome. A U2 la tarea se le dio también por escrito, por su discapacidad auditiva. En las dos sesiones se pidió pensar en voz alta y el facilitador no ayudó durante la tarea.", "j", 11)
H("6.2 Participantes", 2)
tabla([["Código", "Edad", "Ocupación y relación con los perfiles del PA1", "Contexto y dispositivo"],
       ["U1", PRU["U1"]["edad"], "Ama de casa con negocio propio. Coincide con Jimena: atiende su negocio y usa el celular", "Sin condición de accesibilidad; celular con Chrome"],
       ["U2", PRU["U2"]["edad"], "Estudiante con un pequeño negocio aparte. Relación parcial con Jimena", "Discapacidad auditiva real; laptop con Chrome"]],
      [1.6, 1.4, 8.0, 5.0], 9.5, centradas=(0, 1))
P("No se publican nombres: solo código, edad, ocupación y relación con los perfiles. El consentimiento de U2, con discapacidad real, quedó grabado al inicio de su sesión. "
  "U1 es la persona de más edad de la prueba, pero tiene 40 años: no se probó con un bodeguero de la edad y las limitaciones de Don Teo, y se declara como limitación.", "j", 11)
fila_imagenes([(IM("prueba", "U1.png"), "U1 · celular en mano"), (IM("prueba", "U2.png"), "U2 · pantalla de Ganancias")], 5.4, 9.5)
P("Figura 6. Fotogramas de las sesiones (recortados para no mostrar rostros ni nombres).", "c", 10, cursiva=True)
H("6.3 Comparativa PA2 y PA3", 2)
tabla([["Métrica", "PA2 (Figma)", "PA3 (código)", "Observación"],
       ["Efectividad", "100 % (3 de 3)", "100 % (2 de 2)", "Las dos completaron los 5 pasos sin ayuda"],
       ["Eficiencia (tiempo)", "41 s, 53 s y 35 s (sesión completa)", f"{C(T1)} s y {C(T2)} s (solo la tarea; promedio {C(TM)} s)",
        f"No son comparables directamente. Frente al KLM de 14,4 s: {C(round(T1 / 14.4, 1))} y {C(round(T2 / 14.4, 1))} veces. U2 registró dos ventas de productos distintos"],
       ["Satisfacción SUS", "94,2 (95, 90 y 97,5)", f"{C(S1)} y {C(S2)} (promedio {C(SM)})", "Excelente (85 o más) en los dos; no son las mismas personas ni el mismo prototipo"],
       ["Errores detectados", "12 (errores y dudas)", "1 duda observada en el video", "La hoja registró 0 errores; la duda de U2 se describe en 6.4"]], [3.2, 3.8, 4.4, 4.6], 9.5)
P("Cómo se midió el tiempo: con el cronómetro de la hoja de prueba, desde que el facilitador dice “empiece”. Es coherente con los videos: en U1 pasan unos 32 s entre “empiece” y la ganancia en pantalla; "
  "en U2 el facilitador dio por terminada la tarea unos 50 s después, unos segundos tras ver la ganancia y después de registrar dos ventas.", "j", 11)
H("6.4 Errores, observaciones y entrevista", 2)
tabla([["Usuario", "Pantalla", "Qué pasó", "Tipo", "Solución propuesta"],
       ["U2", "Ventas", "Fue primero a la pestaña Ventas buscando registrar la venta y dijo que ahí no la registraba; después usó el botón Nueva venta",
        "Equivocación", "Mantener el registro desde Inicio; evaluar renombrar la pestaña como “Historial de ventas” y repetir la prueba"]], [1.6, 2.0, 6.4, 2.4, 3.6], 9)
P("En U1 no se observó ningún error: registró la venta con el teclado numérico del celular, vio sus ganancias y probó el filtro de fechas con el calendario. "
  "Dijo que el sistema le ayuda a ver los productos que tiene y las ganancias semanales y mensuales. U2 exploró Ventas, la edición de una venta, Ganancias con el gráfico y sus filtros.", "j")
tabla([["Pregunta", "U1", "U2"],
       ["¿Qué fue lo más difícil?", "Nada; le parece entendible y le ayuda bastante", "Nada; le parece muy intuitivo y fácil de usar"],
       ["¿Qué cambiarías?", "Nada; todo le parece bien", "Nada; lo ve perfecto y sencillo"],
       ["¿Confiarías en el sistema?", "Sí; ganan tiempo al vender y le parece muy positivo", "Sí, lo usaría"]], [3.4, 6.3, 6.3], 9)
P("Las respuestas de la tabla son un resumen de lo escrito en la hoja y lo dicho en los videos, no citas textuales.", "j", 10, cursiva=True)
H("6.5 Accesibilidad con la persona con discapacidad auditiva", 2)
P("No se encontraron barreras en el sistema: no usa sonido ni video, y los mensajes de error, confirmación y estado son visuales y con texto. La barrera estuvo en el protocolo, "
  "porque las instrucciones eran habladas, y se resolvió entregando la tarea por escrito. Para próximas pruebas conviene tener el guion de la tarea escrito para todos los participantes. "
  "No hubo prueba con una persona con discapacidad visual o motora real: esos casos solo se comprobaron de forma automática (teclado, zoom y reflow, secciones 4 y 5.2).", "j")
P("En la hoja el contexto de U2 quedó marcado como “lector de pantalla”, pero corresponde a su discapacidad auditiva: la hoja no tenía esa opción y ya se agregó. {{Confirmar con quien llenó la hoja que no se usó un lector de pantalla}}", "j", 11)
P(f"**Satisfacción (SUS).** U1 obtuvo {C(S1)} y U2 {C(S2)}, con promedio {C(SM)}: excelente en los dos casos. Las respuestas completas están en el Anexo B.", "j")

'''
s = s[:a] + s6 + s[b:]

a = s.index('P("**¿Resolvió el problema inicial?**'); b = s.index('P("**Limitaciones.**')
s = s[:a] + '''P("**¿Resolvió el problema inicial?** En lo técnico sí: el sistema permite registrar una venta, emitir un comprobante simulado y ver la ganancia sin internet y sin mouse. "
  f"Las dos personas que lo probaron completaron la tarea sin ayuda ({C(T1)} y {C(T2)} s), con una sola duda, y las dos dijeron que lo usarían. El SUS fue de {C(S1)} y {C(S2)} (promedio {C(SM)}), en el rango excelente. "
  "Con solo dos participantes es una señal alentadora, no una medición cerrada.", "j")
''' + s[b:]
s = rep(s, "solo se probó con tres personas y ninguna tenía", "solo se probó con dos personas y ninguna tenía")
a = s.index('tabla([["N.º", "Afirmación", "U1", "U2"]]'); b = s.index("\n", a)
s = s[:a] + '''tabla([["N.º", "Afirmación", "U1", "U2"]] + [[str(i), t, PRU["U1"][f"sus{i}"], PRU["U2"][f"sus{i}"]] for i, t in enumerate(SUS, 1)]
      + [["", "**Puntaje SUS**", C(S1), C(S2)]], [1.1, 11.3, 1.8, 1.8], 9.5, centradas=(0, 2, 3))''' + s[b:]
s = rep(s, "El PA3 convirtió esos hallazgos", "El PA3 convirtió esos hallazgos")
guardar(p, s)

# ================= PPT ANIMADO =================
p = R + r"\tools\build_ppt_animado.py"; s = leer(p)
a = s.index("# ====================== 5. PRUEBA CON USUARIOS ======================"); b = s.index("# ====================== 6. HALLAZGOS ======================")
s5 = '''# ====================== 5. PRUEBA CON USUARIOS ======================
s = nueva()
titulo(s, "Dos personas completaron la tarea sin ayuda, una con discapacidad auditiva")
u1 = imagen(s, IM("prueba", "U1.png"), 1.0, 1.6, 3.0, 3.9, "Celular de la participante U1 mostrando la pantalla de ganancias")
u2 = imagen(s, IM("prueba", "U2.png"), 1.0, 1.6, 3.0, 3.9, "Pantalla de ganancias durante la prueba de U2")
forma(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.4, 1.4, 4.4, 5.4, MARRON, None, 0.04)
texto(s, 0.7, 1.55, 3.8, 0.9, "100 %", 44, True, BLANCO, TITULO); texto(s, 0.7, 2.4, 3.8, 0.4, "efectividad: 2 de 2 personas", 16, False, DURAZNO)
texto(s, 0.7, 3.0, 3.8, 0.9, "90 / 100", 44, True, BLANCO, TITULO); texto(s, 0.7, 3.85, 3.8, 0.7, "SUS promedio: 92,5 y 87,5, excelente", 16, False, DURAZNO)
texto(s, 0.7, 4.65, 3.8, 0.9, "34 s · 53 s", 40, True, BLANCO, TITULO); texto(s, 0.7, 5.5, 3.8, 0.7, "solo la tarea (KLM estimado: 14,4 s)", 16, False, DURAZNO)
texto(s, 0.7, 6.15, 3.8, 0.5, "1 duda observada", 18, True, BLANCO)
xs = [5.6, 9.2]; casos = [("U1 · 40 años", "celular · SUS 92,5"), ("U2 · 22 años", "discapacidad auditiva · SUS 87,5")]
caps = [texto(s, x, 5.7, 3.4, 1.0, list(c), 17, True, MARRON, alin=PP_ALIGN.CENTER) for c, x in zip(casos, xs)]
dxs = [x - 1.0 for x in xs]
animar(s, [[dict(kind="path", shape=u1, dx=dxs[0], dy=0, dur=1000), dict(kind="fade", shape=caps[0], dur=600, delay=600)],
           [dict(kind="path", shape=u2, dx=dxs[1], dy=0, dur=1000), dict(kind="fade", shape=caps[1], dur=600, delay=600)]])
transicion(s, '<p:cover dir="l"/>')
notas(s, "Dos sesiones grabadas. Tiempo del cronómetro de la hoja de prueba: U1 34,3 s y U2 53,4 s (U2 registró dos ventas). SUS: U1 92,5 y U2 87,5, ambos excelentes. U1 usó un celular; U2 una laptop y tiene discapacidad auditiva real: no se encontraron barreras en el sistema porque no usa sonido; la barrera fue del protocolo y se resolvió dando la tarea también por escrito. Única duda: U2 fue primero a Ventas a registrar y luego encontró Nueva venta. Limitación: son dos personas y ninguna tiene las limitaciones de Don Teo.")

'''
s = s[:a] + s5 + s[b:]
s = rep(s, '"Código · 11 criterios · 3 pruebas"', '"Código · 11 criterios · 2 pruebas"')
s = rep(s, "El PA3 cerró con tres personas: dos comunes y una con discapacidad auditiva.", "El PA3 cerró con dos personas: una adulta con negocio propio y una con discapacidad auditiva.")
s = rep(s, "y tres personas lo usaron sin ayuda.", "y dos personas lo usaron sin ayuda.")
guardar(p, s)

# ================= ENSAYO =================
p = R + r"\ENSAYO_PA3.md"; s = leer(p)
s = rep(s, "5. **Prueba con usuarios (2 min).** [completar con los datos finales que confirmen]. Decir lo que se midió y lo que no.",
        "5. **Prueba con usuarios (2 min).** Dos personas: U1 (40 años, negocio propio, celular) y U2 (22 años, discapacidad auditiva, laptop). Efectividad 100 %, tarea en 34 y 53 s, SUS 92,5 y 87,5 (promedio 90, excelente). Una duda: U2 fue primero a Ventas. Decir con claridad que son dos personas y que ninguna tiene las limitaciones de Don Teo.")
s = rep(s, "Decir con claridad que la captura con la extensión WAVE o axe DevTools [completar cuando esté].", "WAVE sobre el sitio publicado: primero 1 error (referencia ARIA rota), corregido, y después 0 errores, 0 contraste y 0 alertas, AIM 10/10.")
guardar(p, s)

# ================= HOJA DIGITAL: opción de discapacidad auditiva =================
p = R + r"\PRUEBA_CON_USUARIOS.html"; s = leer(p)
s = rep(s, '<label class="opcion"><input type="checkbox" name="ctx_lector"> Lector de pantalla</label>',
        '<label class="opcion"><input type="checkbox" name="ctx_lector"> Lector de pantalla</label>\n      <label class="opcion"><input type="checkbox" name="ctx_auditiva"> Discapacidad auditiva</label>\n      <label class="opcion"><input type="checkbox" name="ctx_otra"> Otra condición</label>')
s = rep(s, "['una_mano', 'teclado', 'zoom', 'lector', 'ninguno']", "['una_mano', 'teclado', 'zoom', 'lector', 'auditiva', 'otra', 'ninguno']")
guardar(p, s)
print("pasado a dos personas")
