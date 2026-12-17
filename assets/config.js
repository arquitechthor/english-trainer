/** Configuración de English Trainer para el motor común (assets/datos.js, voz.js, leccion.js, inicio.js). */
window.CURSO_CONFIG = {
  nombre: 'English Trainer',
  clave: 'english-trainer',            // prefijo de localStorage
  voz: 'en-GB',                        // idioma de la voz (si no hay británica, cualquier voz en inglés)
  lang: 'en',
  nombreIdioma: 'inglés',
  nombreIdiomaMayus: 'Inglés',
  nombreMapa: 'plano',
  iconoLugar: 'Ⓜ',
  palabraLeccion: 'Estación',
  palabraLecciones: 'estaciones',
  textoBloqueada: 'Estación cerrada.',
  textoSuperada: '¡Superada! El tren sigue hacia la siguiente estación.',
  textoDesbloquea: 'Se abren las estaciones',
  mapaLineas: true,                    // la lección abre con el plano de su(s) línea(s) (leccion.js)
  textoFinal: '¡Has recorrido toda la red! Pronto habrá nuevas líneas.',
};

// Progreso en la cuenta Kopi (assets/cuenta.js, fichero común a todas las webs de estudio): sin cuenta se
// pueden leer las lecciones, pero no hacer los ejercicios ni guardar nada.
window.KOPI_SITIO = {
  site: window.CURSO_CONFIG.clave,     // {site} de la API (STUDY_SITES en kopi-media-admin)
  nombre: window.CURSO_CONFIG.nombre,
  claves: { progreso: `${window.CURSO_CONFIG.clave}.progreso` },
  clavesAntiguas: [`${window.CURSO_CONFIG.clave}.sincronizacion`],
  eventoSincronizado: 'curso:sincronizado',
};
