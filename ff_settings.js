// Configuracoes da extensao (compartilhadas entre o MakerWorld e a pagina de opcoes).

const FF_SETTING_DEFAULTS = {
  // Impressora de destino
  printerModel: 'Flashforge Creator 5', // ou 'Flashforge Creator 5 Pro'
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
