// Configuracoes da extensao (compartilhadas entre o MakerWorld e a pagina de opcoes).

const FF_SETTING_DEFAULTS = {
  // Impressora de destino
  printerModel: 'Flashforge Creator 5', // um dos modelos de FF_BRAND.models
  nozzle: 'auto',                       // 'auto' = mesmo bico do projeto (se a C5 tiver), senao 0.4

  // Perfil de processo
  printProfileMode: 'preserve',         // 'preserve' = altura de camada do autor | 'force'
  forcedLayerHeight: '0.20',
  keepAuthorSettings: true,             // aplica paredes, preenchimento, suporte... do autor

  // Filamentos
  filamentPresetMode: 'generic',        // 'generic' = Generic PLA/PETG... | 'flashforge' = perfis da marca
  padFilaments: true,                   // completa ate 4 filamentos (um por cabecote)

  // Ajustes
  fixPlatePositions: true,              // reposiciona placas quando a mesa de origem e diferente
  forceExcludeObject: false,

  // Download do arquivo convertido (herdado da extensao do U1)
  downloadMethod: null,
  forceDownloadFilename: false,

  // Diagnostico
  debugReport: true,
  u1TestFault: 'none',
};

// Marca e modelos. "family" e a pasta de perfis em assets/ff (cada familia foi
// gerada e conferida em separado no Flash Studio).
const FF_BRAND = {
  vendor: 'FlashForge',
  slicer: 'Flash Studio',
  repo: 'makerworld-to-flashforge-c5',
  defaultModel: 'Flashforge Creator 5',
  models: [
    { id: 'Flashforge Creator 5', label: 'Creator 5', bed: '256 × 256 mm', family: 'c5' },
    { id: 'Flashforge Creator 5 Pro', label: 'Creator 5 Pro', bed: '256 × 256 mm', family: 'c5' },
    { id: 'Flashforge AD5X', label: 'AD5X', bed: '220 × 220 mm', family: 'ad5x' },
  ],
};

function ffBrandModel(id) {
  return FF_BRAND.models.find(m => m.id === id) ||
    FF_BRAND.models.find(m => m.id === FF_BRAND.defaultModel);
}

if (typeof globalThis !== 'undefined') {
  globalThis.FF_BRAND = FF_BRAND;
  globalThis.ffBrandModel = ffBrandModel;
}
if (typeof module !== 'undefined' && module.exports) {
  module.exports = { FF_SETTING_DEFAULTS, FF_BRAND, ffBrandModel };
}
