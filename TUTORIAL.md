# Passo a passo: MakerWorld → FlashForge Creator 5 (para vídeo e tutorial)

Roteiro pronto para gravar e para publicar como tutorial escrito. Cada parte diz
**o que fazer** e **o que mostrar na tela**.

---

## Parte 0 — O problema (abertura do vídeo)

**Falar:** quase todo modelo bom do MakerWorld vem com um perfil de impressão
pronto, mas ele é um projeto do **Bambu Studio**. Quem tem uma **Creator 5** abre
no Flash Studio e cai em avisos, perfil de impressora errado, ajustes do autor
que somem quando você troca a impressora, e placas fora da mesa quando o modelo
foi feito para uma H2D/H2S.

**Mostrar:** um modelo no MakerWorld com várias cores e placas; o mesmo arquivo
aberto direto no Flash Studio com os avisos.

**Falar:** a comunidade da Snapmaker resolveu isso com a extensão *MakerWorld to
Snapmaker U1*, que é código aberto. A gente fez a mesma coisa para a C5.

---

## Parte 1 — Instalar a extensão

1. Baixe o ZIP `makerworld-to-flashforge-c5-vX.Y.Z.zip` (link na descrição).
2. Descompacte numa pasta fixa, por exemplo `Documentos\Extensoes\makerworld-to-flashforge`.
   **Mostrar:** a pasta com o `manifest.json` dentro.
   **Avisar:** não apague essa pasta; a extensão roda a partir dela.
3. No Chrome, digite `chrome://extensions` na barra de endereço.
4. Ligue **Modo do desenvolvedor** (chave no canto superior direito).
5. Clique em **Carregar sem compactação** e escolha a pasta.
6. Aparece o cartão **MakerWorld to FlashForge C5**. Clique no quebra-cabeça da
   barra e no alfinete para deixar o ícone laranja **C5** visível.

**Dica para o vídeo:** se a pessoa também usa a extensão do Snapmaker U1, as duas
funcionam juntas; cada uma cria o seu botão no MakerWorld.

---

## Parte 2 — Configurar (30 segundos)

Clique no ícone **C5**. A página de configurações abre numa aba.

**Mostrar e explicar rapidamente:**

- **Modelo:** Creator 5 ou Creator 5 Pro.
- **Bico:** "Igual ao do projeto" usa o mesmo bico do autor (se a C5 tiver) e cai
  para 0.4 se não tiver.
- **Manter o perfil do autor:** escolhe o perfil da C5 com a mesma altura de camada.
- **Aplicar os ajustes do autor:** leva paredes, preenchimento, suporte, velocidades.
  **Frisar:** temperatura, ventoinha, retração, troca de cabeçote, torre de purga
  e aceleração ficam de fábrica da C5, porque são calibrados para a máquina.
- **Filamentos genéricos** ou **perfis da FlashForge**.

Tudo salva sozinho.

---

## Parte 3 — Converter direto no MakerWorld

1. Entre na sua conta do MakerWorld (precisa estar logado para baixar).
2. Abra um modelo. Em **Arquivos de impressão**, logo abaixo dos menus
   "Todas as impressoras" e "Cores de impressão", aparece o botão **FlashForge C5**.
   **Mostrar:** o botão com a bolinha colorida.
3. Clique no botão **FlashForge C5** (ele fica colorido) e escolha o perfil que quer.
4. O botão verde muda para **Converter para FlashForge C5**. Clique.
5. O botão mostra **Convertendo perfil** e depois **Projeto da C5 pronto**.
   O arquivo `...-C5.3mf` aparece nos downloads do Chrome.

**Se der erro:** o botão mostra **Falha na conversão** e o menu ao lado tem
**Copiar relatório de erro**. Cole o relatório numa issue do GitHub.

---

## Parte 4 — Abrir no Flash Studio e conferir

Abra o `-C5.3mf` no Flash Studio (duplo clique ou Arquivo → Abrir projeto).

**Mostrar o que conferir:**

1. **Impressora:** Flashforge Creator 5 0.4 nozzle (sem aviso de perfil desconhecido).
2. **Processo:** por exemplo `0.20mm Standard @FF C5`, com os ajustes do autor
   marcados como alterados (ícone de "modificado" ao lado do perfil).
3. **Filamentos:** um por cabeçote, com as cores do projeto.
4. **Placas:** todas dentro da mesa, na mesma arrumação do autor.
5. **Fatiar** e mostrar o tempo e o consumo.

**Casos para comentar no vídeo:**

- Modelo com **mais de 4 cores**: todas as cores ficam; o Flash Studio agrupa as
  extras nos 4 cabeçotes (vai ter troca manual de filamento).
- Modelo feito para **H2D/H2S/H2C** (mesa maior): as placas já vêm movidas para a
  mesa de 256 × 256; confira se as peças cabem.
- Placa **objeto por objeto**: a C5 precisa de 92 mm de folga entre peças nesse
  modo; se acusar peças próximas, use **Organizar** ou mude para **Por camada**.

---

## Parte 5 — Converter um arquivo que já está no computador

1. Clique no ícone **C5**.
2. Role até **Converter um 3MF que já está no computador**.
3. Arraste o `.3mf` (ou **Escolher arquivo 3MF**).
4. O convertido vai para Downloads e a página mostra o relatório: origem, perfil
   escolhido, filamentos por cabeçote e a lista de ajustes do autor aplicados.

---

## Parte 6 — Bastidores: como foi feito (para quem gosta de técnica)

**1. Ponto de partida.** A extensão do U1 é código aberto (MIT). Ela tem três
partes: a integração com o MakerWorld (cria o botão e "pega" o download
oficial do site, que já vem autenticado), o motor de conversão e o download do
arquivo convertido. A integração e o download foram reaproveitados; o motor foi
reescrito para o Flash Studio.

**2. Engenharia reversa do formato do Flash Studio.** Um `.3mf` é um ZIP. As
configurações ficam em `Metadata/project_settings.config` (um JSON). Comparamos
um projeto salvo pelo próprio Flash Studio com os perfis de fábrica que vêm na
pasta de instalação (`resources\profiles\Flashforge`):

- o Flash Studio grava **680 chaves**; os perfis de máquina, processo e
  filamento cobrem cerca de 400, o resto são valores padrão do programa;
- os perfis usam herança (`inherits`): o "Generic PLA @FF C5" herda do
  "Generic PLA @System", que herda do `fdm_filament_pla`. O pai tem que ser
  procurado primeiro no mesmo fornecedor, senão o diâmetro do filamento sai
  2.85 mm em vez de 1.75 mm;
- a lista `different_settings_to_system` diz quais ajustes foram mudados em
  relação ao perfil de fábrica. **Sem ela o Flash Studio joga fora os ajustes ao
  abrir o projeto na tela.**

O script `tools/gerar_perfis.py` faz isso automaticamente e grava os perfis
"achatados" em `assets/ff`.

**3. Conversão.** Base = perfil de fábrica da C5 → por cima, só os ajustes que o
autor mudou e que não dependem da máquina → filamentos da C5 com as cores do
projeto → placas reposicionadas se a mesa for de outro tamanho.

**4. Teste de verdade.** Cada arquivo convertido foi **fatiado pelo próprio
Flash Studio** pela linha de comando (`tests\batch-slice.ps1`), e o G-code foi
conferido: impressora, perfil, camada, preenchimento e temperaturas certas.
Dois erros só apareceram assim: chaves de filamento vazias ("Invalid value") e
listas por filamento com tamanho errado em modelos de 5+ cores.

---

## Roteiro sugerido (8 a 10 minutos)

| Tempo | Cena |
| --- | --- |
| 0:00 | Gancho: "Baixou do MakerWorld e a C5 não aceita? Um clique resolve." |
| 0:20 | O problema (Parte 0) |
| 1:00 | Instalação (Parte 1) |
| 2:30 | Configurações (Parte 2) |
| 3:15 | Converter no MakerWorld (Parte 3), com um modelo multicor |
| 4:30 | Abrir e conferir no Flash Studio, fatiar (Parte 4) |
| 6:00 | Arquivo local (Parte 5) |
| 6:45 | Bastidores rápidos (Parte 6) |
| 8:00 | Créditos (extensão do U1), link do GitHub, pedir feedback e relatórios de erro |

---

## Publicar para a comunidade

1. Crie um repositório no GitHub (ex.: `makerworld-to-flashforge-c5`) e suba a pasta.
2. Gere o ZIP de instalação: `powershell -ExecutionPolicy Bypass -File tools\empacotar.ps1`
   (cria `dist\makerworld-to-flashforge-c5-vX.Y.Z.zip`).
3. Em **Releases → Draft a new release**, anexe o ZIP. Esse é o link da descrição do vídeo.
4. Mantenha `LICENSE`, `LICENSE-POLYFORM` e `THIRD_PARTY_NOTICES.md`: a parte
   derivada do projeto original só pode ser usada **sem fins comerciais**
   (pode fazer vídeo, tutorial e distribuir grátis; não pode vender a extensão).
5. Opcional: publicar na Chrome Web Store (conta de desenvolvedor com taxa única
   de US$ 5). Aí a instalação vira "Adicionar ao Chrome", sem modo desenvolvedor.
