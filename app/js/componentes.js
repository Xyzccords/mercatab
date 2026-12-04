// Página de componentes: muestra las mismas piezas que usa la app y mide su tamaño táctil en pantalla.
(() => {
  const APP = 'index.html';
  const $ = id => document.getElementById(id);

  // medir: selector del control cuyo tamaño se escribe bajo la muestra.
  const muestra = (nombre, pieza, { medir = '', nota = '', llena = false } = {}) => `
    <figure class="muestra"${medir ? ` data-medir="${medir}"` : ''}>
      <div class="muestra__pieza${llena ? ' muestra__pieza--llena' : ''}">${pieza}</div>
      <figcaption><strong>${nombre}</strong>${nota}<span class="medida"></span></figcaption>
    </figure>`;

  const boton = (clases, contenido, extra = '') => `<button type="button" class="boton ${clases}"${extra}>${contenido}</button>`;
  $('botones').innerHTML = [
    muestra('Primario', boton('', `${icono('guardar')}<span>Guardar</span>`), { medir: '.boton' }),
    muestra('Secundario', boton('boton--sec', 'Volver'), { medir: '.boton' }),
    muestra('Peligro', boton('boton--peligro', `${icono('cerrar')}<span>Cancelar</span>`), { medir: '.boton' }),
    muestra('Pequeño', boton('boton--chico', `${icono('mas')}<span>Nueva venta</span>`), { medir: '.boton' }),
    muestra('Solo ícono', boton('boton--icono boton--sec', icono('lapiz'), ' aria-label="Editar"'), { medir: '.boton', nota: 'Lleva nombre para el lector de pantalla. ' }),
    muestra('Deshabilitado', boton('', 'Enviar a SUNAT', ' disabled'), { medir: '.boton' })
  ].join('');

  const productos = [
    ['Con foto', { id: 'p1', nombre: 'Aceite Primor Vegetal (1L)', stock: 24, unidad: 'Unid.', precio: 9.8, foto: 'img/aceite.jpg', altFoto: 'Botella de aceite vegetal de un litro' }],
    ['Sin foto', { id: 'p2', nombre: 'Fideos Don Vittorio (500g)', stock: 30, unidad: 'Unid.', precio: 3.5, foto: '' }],
    ['Con stock bajo', { id: 'p3', nombre: 'Arroz Costeño (5kg)', stock: 4, unidad: 'Unid.', precio: 20, foto: 'img/arroz.jpg', altFoto: 'Bolsa de arroz de cinco kilos' }]
  ];
  $('tarjetas').innerHTML = productos.map(([nombre, p]) =>
    muestra(nombre, `<ul class="lista">${Vistas.tarjetaProducto(p, APP)}</ul>`, { medir: '.acciones .boton', nota: 'Botones de editar y eliminar. ', llena: true })).join('');
  $('tarjetas').onclick = e => {
    const b = e.target.closest('[data-accion="eliminar"]');
    if (b) UI.confirmar({ titulo: '¿Eliminar producto?', texto: 'Así se ve la ventana de confirmación. En esta página no se borra nada.', si: 'Eliminar' });
  };

  $('barras').innerHTML = [['inicio', 'Inicio'], ['productos', 'Productos'], ['ventas', 'Ventas'], ['ganancias', 'Ganancias'], ['perfil', 'Perfil']].map(([id, nombre]) =>
    muestra(`Activa: ${nombre}`, `<div class="barra">${UI.barra(id, APP)}</div>`, { medir: '.barra a', nota: 'Cada sección. ', llena: true })).join('');

  $('otros').innerHTML = [
    muestra('Selector de periodo', `<fieldset class="segmentado" aria-label="Periodo">${['Semana', 'Mes', 'Fechas'].map((n, i) =>
      `<div><input type="radio" name="periodo" id="periodo-${i}"${i ? '' : ' checked'}><label for="periodo-${i}">${n}</label></div>`).join('')}</fieldset>`, { medir: '.segmentado label', nota: 'Cada opción. ', llena: true }),
    muestra('Ver contraseña', boton('boton--icono boton--sec', icono('ojo'), ' aria-label="Mostrar contraseña" aria-pressed="false"'), { medir: '.boton' }),
    muestra('Ventana de confirmación', boton('boton--sec', 'Abrir la ventana', ' id="abrir"'), { medir: '.boton', nota: 'El foco empieza en Cancelar. ' })
  ].join('');
  $('abrir').onclick = () => UI.confirmar({ titulo: '¿Eliminar venta?', texto: 'Esta acción no se puede deshacer.', si: 'Eliminar' });

  $('pantallas').innerHTML = [['inicio', 'Inicio'], ['productos', 'Productos'], ['productos/nuevo', 'Agregar producto'], ['ventas', 'Ventas'], ['ventas/nueva', 'Agregar venta'],
    ['ganancias', 'Ganancias'], ['perfil', 'Perfil'], ['login', 'Iniciar sesión'], ['registro', 'Crear cuenta'], ['comprobantes', 'Comprobantes']]
    .map(([ruta, nombre]) => `<li><a class="boton boton--sec boton--chico" href="${APP}#/${ruta}">${nombre}</a></li>`).join('');

  function medir() {
    document.querySelectorAll('[data-medir]').forEach(m => {
      const r = m.querySelector(m.dataset.medir).getBoundingClientRect();
      m.querySelector('.medida').textContent = `Mide ${Math.round(r.width)} × ${Math.round(r.height)} px.`;
    });
  }
  document.fonts.ready.then(medir);
  window.addEventListener('resize', medir);
})();
