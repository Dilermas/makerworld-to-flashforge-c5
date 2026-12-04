# MakerWorld to FlashForge C5

**[Instalar pela Chrome Web Store / Install from the Chrome Web Store](https://chromewebstore.google.com/detail/makerworld-to-flashforge/kbogahfogifcbjiadpchhbnipfcognkc)**

Extensão para Chrome (e outros navegadores Chromium) que converte os perfis de
impressão do **MakerWorld** e projetos do **Bambu Studio** em projetos nativos do
**Flash Studio** para a **FlashForge Creator 5** e **Creator 5 Pro**.

No MakerWorld aparece um botão **FlashForge C5** logo abaixo dos filtros
"Todas as impressoras" e "Cores de impressão". Ao ligá-lo, o botão de download vira **Converter para FlashForge C5**. Um
clique baixa o arquivo `-C5.3mf`, pronto para abrir no Flash Studio.

<p align="center">
  <img src="screenshots/makerworld-botao-c5.png" alt="Botão FlashForge C5 ligado e botão Converter para FlashForge C5 no MakerWorld" width="420">
</p>

> Fork da extensão [MakerWorld to Snapmaker U1](https://github.com/Dragon2203/makerworld-to-snapmaker-u1)
> (Dragon2203, gwmeek, thadius83), adaptado para o Flash Studio. Gratuito e sem fins comerciais.

> **MakerWorld novo (dez/2026):** o site trocou a fileira de abas de impressora
> ("Todos", "A1 mini"…) pelos menus "Todas as impressoras" e "Cores de impressão".
> A partir desta versão a extensão mostra o seu botão logo abaixo desses menus;
> onde a fileira antiga ainda existir, ela continua aparecendo como aba.

*English summary at the end.*

## Esta edição (1.1.0)

Edição modificada da "MakerWorld to FlashForge C5" 1.0.1. O conversor é o do
projeto original; o que mudou aqui:

- O botão não pisca mais quando há outras extensões de conversão instaladas
  (Snapmaker U1, Anycubic Kobra X): só uma fica ligada por vez.
- Botão no visual do próprio MakerWorld (texto e contorno verdes quando ligado).
- Ícone novo.
- Aviso quando a torre de purga do autor é bem mais estreita que a da Creator 5
  e pode conflitar com a peça.
- Conversão conferida em lote: 30 projetos reais do MakerWorld convertidos e
  fatiados pelo Flash Studio 1.7.24 (`tests/convert.cjs`).


---

## O que a conversão faz

| Parte do projeto | O que acontece |
| --- | --- |
| Peças, pintura de cores, placas, objetos, modificadores | Copiados como estão |
| Impressora | Creator 5 ou Creator 5 Pro (bico 0.25 / 0.4 / 0.6 / 0.8) |
| Perfil de processo | Perfil de fábrica da C5 com a altura de camada mais próxima da do autor |
| Ajustes do autor (paredes, preenchimento, suporte, topo/fundo, velocidades, costura…) | Aplicados por cima do perfil da C5 |
| Temperaturas, ventoinhas, retração, troca de cabeçote, torre de purga, acelerações | **Ficam de fábrica da C5** (são calibrados para a máquina) |
| Filamentos | Perfil da C5 do mesmo tipo (Generic PLA, PETG, PLA Silk, TPU…), com as cores do projeto |
| Mais de 4 cores | Todas mantidas; o Flash Studio agrupa as cores extras nos 4 cabeçotes |
| Mesa diferente (A1 mini, H2D, H2S, H2C…) | Cada placa é levada para a mesa de 256 × 256 mm da C5 |
| G-code já fatiado para a Bambu | Removido |

O arquivo gerado tem exatamente a mesma estrutura de um projeto salvo pelo
próprio Flash Studio, inclusive a lista de ajustes alterados
(`different_settings_to_system`). Sem essa lista o Flash Studio descartaria os
ajustes do autor ao abrir o projeto.

Tudo roda **no seu navegador**: nenhum arquivo é enviado para servidor nenhum,
não precisa de conta nem de programa extra.

## Instalação

O jeito mais fácil é pela [Chrome Web Store](https://chromewebstore.google.com/detail/makerworld-to-flashforge/kbogahfogifcbjiadpchhbnipfcognkc): um clique em
**Usar no Chrome** e as atualizações chegam sozinhas.

### Modo desenvolvedor (a partir do código)

1. Baixe o ZIP da versão mais recente e descompacte numa pasta que não vai apagar
   (ex.: `Documentos\Extensoes\makerworld-to-flashforge`).
2. No Chrome, abra `chrome://extensions`.
3. Ligue **Modo do desenvolvedor** (canto superior direito).
4. Clique em **Carregar sem compactação** e escolha a pasta descompactada
   (a que tem o `manifest.json`).
5. Fixe o ícone **3MF → C5** na barra (ícone de quebra-cabeça → alfinete).

Edge: `edge://extensions`. Brave: `brave://extensions`. Mesmo procedimento.

## Como usar

### Direto no MakerWorld

1. Entre na sua conta do MakerWorld e abra um modelo.
2. Em **Arquivos de impressão**, clique no botão **FlashForge C5**, logo abaixo de
   "Todas as impressoras". Ele fica colorido (clique de novo para desligar).
3. Escolha o perfil de impressão que quer converter.
4. Clique em **Converter para FlashForge C5**.
5. O arquivo `nome-do-perfil-C5.3mf` vai para a pasta Downloads.
6. Abra no Flash Studio, confira as placas e os filamentos e fatie.

![Página de um modelo no MakerWorld com o botão FlashForge C5 ligado](screenshots/makerworld-pagina-c5.jpg)

### Arquivo que já está no computador

1. Clique no ícone **C5** da extensão.
2. Em **Converter um 3MF que já está no computador**, arraste o `.3mf` ou clique
   em **Escolher arquivo 3MF**.
3. O convertido vai para Downloads e a página mostra o relatório (perfil
   escolhido, filamentos, ajustes do autor aplicados, avisos).

## Configurações

Clique no ícone da extensão:

- **Impressora:** Creator 5 ou Creator 5 Pro; bico igual ao do projeto ou fixo.
- **Perfil de impressão:** manter a camada do autor (recomendado) ou sempre usar um perfil da C5.
- **Aplicar os ajustes do autor:** desligue para usar só o perfil de fábrica.
- **Filamentos:** genéricos (recomendado) ou perfis da marca FlashForge.
- **Completar até 4 filamentos:** um por cabeçote, como o Flash Studio grava.
- **Reposicionar placas** e **Excluir objeto**.
- **Download:** mude só se o arquivo vier com nome errado.

## Avisos que podem aparecer

- **Mais de 4 cores:** a C5 tem 4 cabeçotes; o Flash Studio agrupa as cores extras
  e vai ser preciso trocar filamento durante a impressão.
- **Impressão objeto por objeto:** o cabeçote da C5 precisa de 92 mm de folga entre
  peças nesse modo. Se o Flash Studio acusar peças próximas demais, use
  **Organizar** na placa ou mude para **Por camada**.
- **Mesa de origem maior que a da C5:** confira se as peças cabem em 256 × 256 mm.

Sempre confira o projeto no Flash Studio antes de imprimir.

## Para quem quer mexer no código

```
manifest.json            extensão (Chrome/Edge/Brave)
content.js, injected.js  integração com o MakerWorld (herdado do U1)
converter.js             etapas, diagnóstico e erros
ff_engine.js             motor de conversão (sem DOM; roda no navegador e no Node)
ff_settings.js           configurações padrão
options.*                página de configurações e conversão local
assets/ff/               perfis da C5 extraídos do Flash Studio
tools/gerar_perfis.py    regenera assets/ff a partir do Flash Studio instalado
tests/convert.cjs        converte um 3MF pela linha de comando (Node)
tests/batch-slice.ps1    converte vários e fatia cada um no Flash Studio (CLI)
```

Converter um arquivo no terminal:

```powershell
node tests/convert.cjs "C:\caminho\modelo.3mf"
```

Quando o Flash Studio for atualizado, regenere os perfis:

```powershell
cd tools
python gerar_perfis.py
```

(Opcional: `--referencia projeto.3mf` com um projeto salvo pelo Flash Studio novo,
para atualizar o formato de referência.)

Testado com o Flash Studio Desktop 1.7.23 (base Orca 2.4.2) e projetos de P1S, P2S, X1C,
A1, A2L, H2S e H2C, com 1 a 16 cores e até 7 placas: todos abrem e fatiam pelo
CLI do Flash Studio, exceto quando a própria geometria pede ajuste (ex.: placa
objeto por objeto com peças próximas).

---

## English summary

Browser extension that converts **MakerWorld** print profiles and **Bambu Studio**
projects into native **Flash Studio** projects for the **FlashForge Creator 5 /
Creator 5 Pro**. It adds a **FlashForge C5** printer tab on MakerWorld and a
**Convert to FlashForge C5** button, plus local drag-and-drop conversion from the
toolbar icon. Geometry, color painting and plates are kept; the C5 factory
profile is used as the base and only the author's portable process changes
(walls, infill, supports, speeds…) are applied on top. Temperatures, fans,
retraction, tool change, prime tower and accelerations stay at C5 defaults.
Everything runs locally in the browser.

Install: `chrome://extensions` → Developer mode → Load unpacked → select the folder.

Fork of [MakerWorld to Snapmaker U1](https://github.com/Dragon2203/makerworld-to-snapmaker-u1).
Licenses: MIT (`LICENSE`) and PolyForm Noncommercial for derived parts
(`LICENSE-POLYFORM`). See `THIRD_PARTY_NOTICES.md`.
