# Revisão de Jubileus, frente B: coerência dos termos (F49)

Data: 09/12/2026. Escopo e ordem decididos por Walber na F49: primeiro a varredura dos termos nos 50 capítulos; depois os lotes de releitura (A) e dúvidas (C).

## Método

1. `varredura_termos.py`: forma ge’ez exata contra palavra portuguesa. Deu 245 formas com variação, quase todas flexão verbal; serviu só para calibrar.
2. `varredura_raizes.py`: cada palavra ge’ez reduzida ao esqueleto de consoantes, trios contíguos tratados como raiz; do lado português, família pelas quatro primeiras letras. Saída `varredura-raizes.md` (173 raízes com duas famílias fortes) e `varredura-pares.md` (115 pares de palavras portuguesas que nunca aparecem juntas no mesmo versículo para a mesma raiz).
3. Leitura dos 115 pares. Descartados: flexão do mesmo verbo, nomes próprios, números, palavras diferentes que só dividem consoantes (ሰምዐ ouvir e ስምዕ testemunho; ስብሕ gordura e ሰብሐ louvar; ዘርእ descendência e semente, sentidos distintos já usados com constância).
4. `conferir_raiz.py`: para 19 raízes candidatas, a forma ge’ez de cada versículo e a palavra portuguesa usada (`conferir-raizes.md`).
5. Verbetes do Leslau abertos em imagem: fannawa p.163/PDF215; ḥanaṣa p.238/PDF290; ḥəzb p.253/PDF305; mʿʿ p.325/PDF377; ʾarwe p.40/PDF92; ʿālam p.61/PDF113; rakaba p.469/PDF521; śarrawa p.535/PDF587; ṭabḥa p.585/PDF637; ḫadaga p.258/PDF310; zamad p.638/PDF690.
6. Contexto lido em `mostrar.md`, `trechos.md` e `abater.md` antes de cada troca.
7. `aplicar_termos.py`: 112 trocas em 75 versículos, no português, nas notas e nas propostas das pendências; cada troca precisa casar uma única vez. Lista completa em `termos-aplicados.json`.
8. `glossario_b.py`: três entradas antigas corrigidas e seção nova no GLOSSARIO.md.
9. Geração: `gerar-html-jubileus.py` (50 capítulos, 1307 versículos, 1308 notas, 244 [?], contagens iguais às anteriores) e `leitura-fluida/gerar.py`. O capítulo 1 tem Markdown próprio e foi corrigido à mão em 1:27.
10. `verificar.py`: português e nota de cada registro presentes no Markdown e no HTML; nenhum travessão longo; última palavra de cada troca presente na leitura fluida. Resultado em `verificacao-b.json`: 1308 registros, 0 falhas.

## Resultado

As unificações e as variações mantidas, com motivo e página, estão na seção “Jubileus: revisão da coerência dos termos” do GLOSSARIO.md. Resumo:

| Ge’ez | Antes | Agora | Versículos mudados |
|---|---|---|---:|
| ፈነወ | enviar e mandar | enviar; despedir para mandar embora | 20 |
| ሐነጸ | construir e edificar | construir | 5 |
| አሕዛብ | nações e povos | nações | 6 |
| ሠረወ | extirpar, arrancar, desarraigar | extirpar | 19 |
| ረከበ | achar e encontrar | achar (encontrar só para ተራከበ) | 6 |
| ተምዐ / ተቈጥዐ | indignar-se e irar-se | irar-se / encolerizar-se | 3 |
| ዓለማት | eras e séculos | eras | 5 |
| አርዌ, አራዊት | animal selvagem e fera | animal selvagem | 4 |
| ጠብሐ | abater, imolar | abater | 4 |
| ቀጽዐ | abater | prostrar | 1 |
| ዘመድ / ትዝምድ | família e parentela | família / linhagem | 2 |
| አማልክት | amlaks | deuses | 2 |

## Limites

- A varredura acha variação entre palavras que o script consegue ligar. Não acha a palavra que o primeiro português pulou nem a que ficou parafraseada; isso é a releitura dos lotes (A).
- ኀደገ ficou com três palavras por sentido; a conferência de cada ocorrência fica nos lotes.
- “eras” não é glosa do Leslau; é forma de trabalho, escolhida por já estar na maioria das ocorrências.
- Abater serve também a ገደለ (38:2) e ሐረደ (50:12), uma ocorrência cada: exceção registrada.
- Não é validação filológica nem aprovação de Walber.
