# Publicar a estante e os leitores na Vercel

Decisões F99 a F102 de DECISOES.md, de 12/12/2026.

## Como está montado

- Endereço do site: https://escrituras-alpha.vercel.app (a estante abre na página inicial). O nome escrituras.vercel.app já pertence a outra pessoa, e a Vercel deu o sufixo -alpha.
- O repositório do projeto fica no GitHub, público: `walbercarvalho/escrituras`, branch `master`.
- O projeto `escrituras` da Vercel está ligado a esse repositório. A cada envio (push) ao GitHub, a Vercel lê `vercel.json`, roda `node ferramentas/leitura-fluida/publicar.mjs` e publica a pasta `site/`.
- `publicar.mjs` não gera os leitores. Ele copia o que `gerar.py` já escreveu em `05-traducao`: a estante (também como `index.html`, a página de entrada) e o leitor de cada livro de `livros.json`, nas mesmas subpastas. Na cópia publicada tira o link "Versão de estudo" e o botão "Ver no estudo", porque as versões de estudo não vão para o site (F100).
- A pasta `site/` não entra no git (`.gitignore`); ela é montada de novo a cada publicação.
- O script para com erro se um leitor não tiver o link ou o botão do estudo (sinal de que o modelo mudou) ou se a estante não tiver link para algum livro. Nesses casos a Vercel mantém no ar a versão anterior.

## Desvio para o portal (F141)

Desde a F141, `vercel.json` leva todos os endereços do site a https://biblia-sagrada.org: cada um dos cinco livros do portal ao seu leitor, e o resto à página Biblioteca. A Vercel continua montando `site/`, mas o visitante não chega a essas páginas. Para os textos novos aparecerem no portal, é preciso exportar (`gerar.py --exportar`) e importar no projeto do portal.

- Quando Tomé ou Pistis Sophia entrarem no portal, acrescente em `vercel.json` uma regra com o endereço do livro, antes da última, que pega tudo.
- Para desfazer o desvio, tire o bloco `redirects` de `vercel.json` e envie ao GitHub. Quem já passou por um desvio definitivo pode continuar sendo levado ao portal, porque o navegador guarda essa resposta.

## Republicar depois de gerar os leitores de novo

1. Gere os leitores e a estante, como no passo 9 do método (AGENTS.md):

   ```powershell
   python ferramentas/leitura-fluida/gerar.py
   ```

2. Confira a cópia do site no computador (opcional, mas recomendado):

   ```powershell
   node ferramentas/leitura-fluida/publicar.mjs
   ```

   O fim da saída deve dizer `site/ pronto: estante e N leitores`, com N igual ao número de livros de `livros.json`.

3. Faça o commit do lote com os leitores, como já manda o método.

4. Envie ao GitHub. É ação externa e na branch principal: só com o sim de Walber.

   ```powershell
   git push origin master
   ```

5. A Vercel publica sozinha em um ou dois minutos. Abra https://escrituras-alpha.vercel.app e confira se ele leva ao portal. O texto se confere antes, na pasta `site/` do computador.

## Livro novo

Basta a entrada nova em `livros.json` e o leitor gerado por `gerar.py`. `publicar.mjs` lê a mesma lista; não há outro lugar para atualizar.

## Se a publicação falhar

No painel da Vercel (vercel.com, projeto `escrituras`, aba Deployments), abra a publicação com erro e leia o registro do build. A mensagem de `publicar.mjs` diz qual arquivo faltou ou mudou.
