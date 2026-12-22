# MakerWorld to FlashForge

**[Instalar pela Chrome Web Store / Install from the Chrome Web Store](https://chromewebstore.google.com/detail/makerworld-to-flashforge/kbogahfogifcbjiadpchhbnipfcognkc)**

Extensão para Chrome (e outros navegadores Chromium) que converte os perfis de
impressão do **MakerWorld** e projetos do **Bambu Studio** em projetos nativos do
**Flash Studio** para impressoras **FlashForge**: **Creator 5, Creator 5 Pro e AD5X**.

> Esta é a continuação da **MakerWorld to FlashForge C5**: a partir da versão 2.0.0 a mesma
> extensão atende vários modelos da marca. Quem já tinha instalado continua com
> o modelo de antes (Creator 5) e só ganha a lista para trocar.

No MakerWorld aparece um botão com o nome da impressora (por exemplo
**FlashForge AD5X ▾**) logo abaixo dos filtros "Todas as impressoras" e "Cores de
impressão". Clique nele, **escolha o seu modelo** na lista, e o botão de download
vira **Converter para FlashForge AD5X**. Um clique baixa o arquivo `-AD5X.3mf`, pronto
para abrir no Flash Studio. A escolha fica salva.

> Derivada da [MakerWorld to Snapmaker U1](https://github.com/Dragon2203/makerworld-to-snapmaker-u1)
> (Dragon2203, gwmeek, thadius83). Gratuito e sem fins comerciais.

## O que a conversão faz

| Parte do projeto | O que acontece |
| --- | --- |
| Peças, pintura de cores, placas, objetos, modificadores, ajustes por objeto | Copiados como estão |
| Texto 3D criado pelo autor no Bambu Studio | Continua igual e abre na ferramenta de texto do Flash Studio para editar |
| Impressora | O modelo escolhido, com o mesmo bico do projeto quando o modelo tem esse bico (senão 0.4) |
| Perfil de processo | Perfil Standard do modelo com a altura de camada mais próxima da do autor |
| Ajustes do autor (qualidade, paredes, preenchimento, suporte, topo/fundo, velocidades, costura…) | Aplicados por cima do perfil de fábrica |
| Temperaturas, ventoinhas, retração, torre de purga, acelerações | **Ficam de fábrica do modelo** (são calibrados para a máquina) |
| Filamentos | Cor do autor + perfil do mesmo material (PLA, PLA Silk, PETG, TPU…) |
| Volumes de purga entre cores | Os do autor |
| Mesa diferente (A1 mini, H2D, H2S…) | Cada placa é levada para a mesa do modelo escolhido |
| G-code já fatiado para a Bambu | Removido |

O arquivo gerado tem a mesma estrutura de um projeto salvo pelo próprio
Flash Studio, inclusive a lista de ajustes alterados
(`different_settings_to_system`).

Tudo roda **no seu navegador**: nenhum arquivo é enviado para servidor nenhum,
não precisa de conta nem de programa extra.

## Instalação

O jeito mais fácil é pela [Chrome Web Store](https://chromewebstore.google.com/detail/makerworld-to-flashforge/kbogahfogifcbjiadpchhbnipfcognkc): um clique em
**Usar no Chrome** e as atualizações chegam sozinhas.

Manual (para testar uma versão antes da loja):

1. Baixe o `.zip` da [última versão](https://github.com/Dilermas/makerworld-to-flashforge-c5/releases/latest) e descompacte.
2. No Chrome, abra `chrome://extensions` e ligue **Modo do desenvolvedor**.
3. Clique em **Carregar sem compactação** e escolha a pasta que tem o `manifest.json`.

Convive com as outras extensões "MakerWorld to …" na mesma página: ligar o
botão de uma desliga o das outras.

## Como usar

### Direto no MakerWorld

1. Entre na sua conta do MakerWorld e abra um modelo.
2. Em **Arquivos de impressão**, clique no botão **FlashForge … ▾** e escolha o
   modelo da sua impressora (só na primeira vez; para trocar, clique de novo).
3. Escolha o perfil de impressão que quer converter.
4. Clique em **Converter para …** (o botão mostra o modelo escolhido).
5. O arquivo convertido vai para a pasta Downloads.
6. Abra no Flash Studio, troque os filamentos pelos seus e fatie.

O modelo também pode ser trocado clicando no ícone da extensão na barra do
navegador. Em **Mais opções** ficam o bico, o perfil de impressão e a conversão
de um `.3mf` que já está no computador.

## Avisos que podem aparecer

- **Mais de 4 cores:** a Creator 5 tem 4 cabeçotes e o IFS da AD5X tem 4 entradas.
- **Temperaturas incompatíveis:** o fatiador recusa misturar materiais de
  temperaturas muito diferentes; troque os filamentos pelos que vai usar.
- **Mesa de origem maior que a do modelo:** confira se as peças cabem.

Sempre confira o projeto no Flash Studio antes de imprimir.

## Para quem quer mexer no código

```
manifest.json            extensão (Chrome/Edge/Brave)
content.js, injected.js  integração com o MakerWorld (herdado do U1)
converter.js             etapas, diagnóstico e erros
ff_engine.js             motor de conversão (sem DOM; roda no navegador e no Node)
mw_text.js               texto 3D do Bambu Studio -> texto editável no fatiador
ff_settings.js           configurações padrão e a lista de modelos (FF_BRAND)
options.*, popup.*       configurações, escolha do modelo e conversão local
assets/ff/<família>/     perfis de fábrica de cada família de modelos, no formato de projeto do Flash Studio
tools/                   regenera os perfis e os ícones usando o Flash Studio instalado
tests/convert.cjs        converte um 3MF pela linha de comando (Node)
```

Converter um arquivo no terminal:

```bash
node tests/convert.cjs "/caminho/modelo.3mf" --modelo "Flashforge AD5X"
```

Quando o Flash Studio for atualizado, regenere os perfis:

```bash
python3 tools/gerar_perfis_ad5x.py   # AD5X (os perfis da Creator 5 vêm da edição 1.1.0)
```

## Testes

Conferida com 83 projetos reais (Bambu A1, A1 mini, P1S, P2S, X1C, X2D, H2C,
H2D e H2S, Anycubic, FlashForge, Creality e Prusa; de 1 a 32 cores; bicos 0.4 e
0.6; PLA, PETG, ABS e fibra de carbono). Todos converteram para os três modelos.

- **Creator 5 e Creator 5 Pro:** o arquivo convertido é idêntico ao da versão
  1.1.0 em 82 dos 83 projetos; o que mudou é a correção de um ajuste de suporte
  em árvore que o Flash Studio recusava.
- **AD5X:** arquivo idêntico ao da extensão da AD5X 1.0.0 nos 83. Com ela, 56
  fatiaram no Flash Studio; 24 têm peças maiores que a mesa de 220 × 220 mm (a
  extensão avisa) e 3 param por problema do projeto de origem.

Quatro projetos foram abertos na janela do Flash Studio e salvos de novo: em
três o arquivo que ele grava sai igual ao convertido; no quarto (bico 0.6) o
Flash Studio mostra os ajustes do autor na tela, mas ao salvar regrava os
valores do perfil.

Ainda não houve teste de impressão na AD5X; se algo sair estranho, abra uma
issue com o link do modelo.

Perfis gerados com o Flash Studio (Orca-Flashforge 2.4.2, perfis 02.04.00.10).

Licenças: MIT (`LICENSE`) e PolyForm Noncommercial para as partes derivadas
(`LICENSE-POLYFORM`). Veja `THIRD_PARTY_NOTICES.md`.
