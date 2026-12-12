// Monta a pasta site/ com a estante e os leitores de leitura fluida (F100, F102).
// Roda na Vercel a cada envio ao GitHub (vercel.json) e pode rodar no computador:
//   node ferramentas/leitura-fluida/publicar.mjs
// Não gera os leitores: copia os que gerar.py já escreveu em 05-traducao.
// Na cópia publicada saem o link "Versão de estudo" e o botão "Ver no estudo",
// porque as versões de estudo não vão para o site (F100).
import { readFileSync, writeFileSync, mkdirSync, rmSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const RAIZ = join(dirname(fileURLToPath(import.meta.url)), "..", "..");
const SITE = join(RAIZ, "site");
const livros = JSON.parse(readFileSync(join(RAIZ, "ferramentas/leitura-fluida/livros.json"), "utf8"));

rmSync(SITE, { recursive: true, force: true });

function grava(rel, texto) {
  const destino = join(SITE, rel);
  mkdirSync(dirname(destino), { recursive: true });
  writeFileSync(destino, texto, "utf8");
}

function tira(texto, padrao, arquivo) {
  const novo = texto.replace(padrao, "");
  if (novo === texto) throw new Error(`Não achei ${padrao} em ${arquivo}: o modelo do leitor mudou?`);
  return novo;
}

const estante = readFileSync(join(RAIZ, "05-traducao/estante.html"), "utf8");
grava("estante.html", estante);
grava("index.html", estante);

for (const f of livros) {
  const rel = f.pasta.replace(/^05-traducao\//, "") + "/" + f.saida;
  let html = readFileSync(join(RAIZ, "05-traducao", rel), "utf8");
  html = tira(html, /<a class="estudo" href="[^"]*">Versão de estudo[^<]*<\/a>\n?/, rel);
  html = tira(html, /<button type="button" data-a="estudo">Ver no estudo<\/button>/, rel);
  if (!estante.includes(`href="${rel}"`)) throw new Error(`A estante não tem link para ${rel}: rode gerar.py.`);
  grava(rel, html);
  console.log("leitor", rel);
}
console.log(`site/ pronto: estante e ${livros.length} leitores`);
