/**
 * Plano de metro (window.CursoMapa) para la portada de English Trainer. Cada lección es una estación
 * ("x"/"y" en una cuadrícula, data/lecciones.json) y cada requisito un tramo de vía con el color de la
 * línea que comparten las dos estaciones. Una estación con varias "lineas" es de correspondencia: se
 * dibuja como un círculo blanco grande con borde negro, como en los planos de metro clásicos.
 * Los tramos siguen ángulos de 0°, 45° y 90° (primero la diagonal y después el tramo recto).
 */
(function () {
  const K = window.Curso;
  const { esc } = K;
  const U = 84;          // px por unidad de cuadrícula
  const M = 70;          // margen

  let Y0 = 0;            // fila más alta del plano (se recorta el hueco de arriba)
  const px = (l) => [M + l.x * U, M + (l.y - Y0) * U];

  /** Tramo octilineal de a a b: diagonal hasta alinear y después recto. */
  function tramo([x1, y1], [x2, y2]) {
    const dx = x2 - x1;
    const dy = y2 - y1;
    const d = Math.min(Math.abs(dx), Math.abs(dy));
    const mx = x1 + Math.sign(dx) * d;
    const my = y1 + Math.sign(dy) * d;
    return `M${x1} ${y1}L${mx} ${my}L${x2} ${y2}`;
  }

  const DESPL = { n: [0, -22, 'middle'], s: [0, 32, 'middle'], e: [20, 5, 'start'], o: [-20, 5, 'end'], ne: [14, -18, 'start'], no: [-14, -18, 'end'], se: [14, 28, 'start'], so: [-14, 28, 'end'] };

  function dibujar(cont, datos, prog) {
    const lineas = datos.lineas;
    Y0 = Math.min(...datos.lecciones.map((l) => l.y));
    const est = new Map(datos.lecciones.map((l) => [l.id, K.estado(l, prog)]));
    const ancho = M * 2 + Math.max(...datos.lecciones.map((l) => l.x)) * U;
    const alto = M * 2 + (Math.max(...datos.lecciones.map((l) => l.y)) - Y0) * U + 50;

    const vias = datos.lecciones.flatMap((l) => (l.requiere || []).map((r) => {
      const o = datos.porId.get(r);
      const linea = l.lineas.find((x) => o.lineas.includes(x)) || l.linea;
      const abierta = est.get(r) === 'superada';
      return `<path class="via${abierta ? ' via-abierta' : ''}" style="--c:${esc(lineas[linea].color)}" d="${tramo(px(o), px(l))}"/>`;
    })).join('');

    const estaciones = datos.lecciones.map((l, i) => {
      const [x, y] = px(l);
      const e = est.get(l.id);
      const corr = l.lineas.length > 1;
      const color = lineas[l.linea].color;
      const [ox, oy, ancla] = DESPL[l.etiqueta || 's'];
      const nombre = `${l.lugar}: ${l.titulo} (${{ superada: 'superada', disponible: 'abierta', bloqueada: 'cerrada' }[e]})`;
      const marca = { superada: '✓', disponible: String(i + 1), bloqueada: '' }[e];
      const lineasTxt = l.lineas.map((k) => `<tspan class="chapa" style="--c:${esc(lineas[k].color)}">●</tspan>`).join('');
      return `<a class="estacion estacion-${e}${corr ? ' correspondencia' : ''}" href="${esc(K.urlLeccion(l.id))}" aria-label="${esc(nombre)}" style="--c:${esc(color)}">
          <title>${esc(nombre)}</title>
          ${e === 'disponible' ? `<circle class="estacion-halo" cx="${x}" cy="${y}" r="${corr ? 20 : 15}"/>` : ''}
          <circle class="estacion-punto" cx="${x}" cy="${y}" r="${corr ? 15 : 11}"/>
          <text class="estacion-marca" x="${x}" y="${y + 4.5}" text-anchor="middle">${esc(marca)}</text>
          <text class="estacion-nombre" x="${x + ox}" y="${y + oy}" text-anchor="${ancla}">${esc(l.lugar)}</text>
          <text class="estacion-tema" x="${x + ox}" y="${y + oy + (oy < 0 ? -16 : 16)}" text-anchor="${ancla}">${lineasTxt} ${esc(l.titulo.split(':')[0])}</text>
        </a>`;
    }).join('');

    const leyendaLineas = Object.values(lineas).map((ln, i) =>
      `<g transform="translate(${M + i * 250} ${alto - 18})"><rect width="34" height="8" rx="4" fill="${esc(ln.color)}"/><text x="44" y="9" class="leyenda-linea">${esc(ln.nombre)}</text></g>`).join('');

    cont.innerHTML = `<div class="plano-scroll"><svg class="plano-metro" viewBox="0 0 ${ancho} ${alto}" role="group" aria-labelledby="plano-titulo">
      <title id="plano-titulo">Plano de metro de English Trainer: cada estación es una lección</title>
      <rect class="plano-fondo" width="${ancho}" height="${alto}" rx="10"/>
      <g class="vias" aria-hidden="true">${vias}</g>
      <g class="estaciones">${estaciones}</g>
      <g aria-hidden="true">${leyendaLineas}</g>
    </svg></div>`;
  }

  window.CursoMapa = { dibujar };
})();
