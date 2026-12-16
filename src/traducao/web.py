"""Página da torre de Babel em miniatura: zigurate de tijolos de barro
com balões de fala em várias línguas ao redor e a tábua de tradução.
Inline, sem CDN, sem rede externa."""

PAGINA_HTML = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 990 — Torre de Babel em Miniatura</title>
<style>
  *{box-sizing:border-box}
  body{margin:0;font-family:Georgia,'Times New Roman',serif;color:#5b3a1e;
    background:#f3e7cf;background-image:radial-gradient(circle at 50% -10%,#fbf3dd 0,transparent 55%)}
  .praca{max-width:1020px;margin:24px auto;padding:24px 28px 36px}
  .cabeca{text-align:center}
  .cabeca h1{margin:0;font-size:30px;letter-spacing:2px;text-transform:uppercase}
  .cabeca p{margin:6px 0 0;font-style:italic;color:#8a6a42}
  .aviso{font-family:ui-monospace,Menlo,monospace;font-size:12.5px;background:#fff3cf;
    border:1px dashed #c98a2d;border-radius:4px;padding:8px 12px;margin:16px 0;text-align:center}
  .palco{display:grid;grid-template-columns:400px 1fr;gap:30px;align-items:start}
  @media(max-width:820px){.palco{grid-template-columns:1fr}}
  .torre-wrap{position:relative;padding-top:8px}
  .balao{position:absolute;background:#fffaf0;border:2px solid #8a6a42;border-radius:16px;
    padding:5px 12px;font-size:15px;box-shadow:2px 3px 0 rgba(91,58,30,.25);white-space:nowrap}
  .balao small{display:block;font-size:10px;letter-spacing:1px;text-transform:uppercase;color:#8a6a42}
  .balao::after{content:"";position:absolute;width:12px;height:12px;background:#fffaf0;
    border-right:2px solid #8a6a42;border-bottom:2px solid #8a6a42;transform:rotate(45deg)}
  .b1{top:6px;left:-6px;transform:rotate(-3deg)} .b1::after{bottom:-8px;right:22px}
  .b2{top:52px;right:-10px;transform:rotate(2deg)} .b2::after{bottom:-8px;left:22px}
  .b3{top:170px;left:-16px;transform:rotate(2deg)} .b3::after{bottom:-8px;right:18px}
  .b4{top:238px;right:-14px;transform:rotate(-2deg)} .b4::after{bottom:-8px;left:18px}
  .tabua{background:#e8d5a8;border:3px solid #8a6a42;border-radius:6px;padding:20px 22px;
    box-shadow:inset 0 0 0 2px #f3e7cf,0 10px 22px rgba(91,58,30,.3)}
  .tabua h2{margin:0 0 12px;font-size:16px;letter-spacing:2px;text-transform:uppercase;text-align:center}
  .linha{display:flex;gap:10px;align-items:end;flex-wrap:wrap}
  label{font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#8a6a42}
  select,input[type=text],textarea{width:100%;margin-top:4px;font-family:Georgia,serif;font-size:16px;
    padding:8px;border:1px solid #b89a68;border-radius:4px;background:#fffaf0;color:#5b3a1e}
  .campo{flex:1;min-width:130px}
  textarea{min-height:64px;resize:vertical}
  button{background:#8a5a2b;color:#fdf6df;border:2px solid #5b3a1e;border-radius:6px;
    font-family:Georgia,serif;font-size:16px;letter-spacing:1px;padding:9px 22px;cursor:pointer}
  button:hover{background:#a06a34}
  .resultado{margin-top:18px;background:#fffaf0;border:1px solid #b89a68;border-radius:6px;padding:16px 18px}
  .resultado .traducao{font-size:24px;line-height:1.35}
  .confianca{font-family:ui-monospace,monospace;font-size:13px;margin-top:8px}
  .barra{height:12px;background:#e2d2ae;border-radius:6px;overflow:hidden;margin-top:4px}
  .barra i{display:block;height:100%;background:#2e6f5e}
  table{width:100%;border-collapse:collapse;font-family:ui-monospace,monospace;font-size:13px;margin-top:12px}
  td,th{padding:6px 8px;border-bottom:1px solid #e2d2ae;text-align:left}
  .amb{color:#b03a2e;font-weight:bold}.des{color:#b03a2e}
  .nuance{font-style:italic;color:#8a6a42;font-size:14px;margin-top:8px}
  .erro{color:#b03a2e;font-family:ui-monospace,monospace;font-size:13px;margin-top:10px}
  footer{margin-top:28px;text-align:center;color:#8a6a42;font-style:italic;font-size:13px}
</style>
</head>
<body>
<div class="praca">
  <div class="cabeca">
    <h1>Torre de Babel · ARA 990</h1>
    <p>Tradução Universal — qualquer língua para qualquer língua, com a nuance à mostra.</p>
  </div>
  <div class="aviso">⚠ Tradutor de brinquedo rotulado: dicionário pequeno entre português e três
  línguas <b>fictícias</b> (velmira, tarku, solenne). Não é tradução real. Roda só aqui (127.0.0.1:9900).</div>

  <div class="palco">
    <div class="torre-wrap">
      <div class="balao b1"><small>velmira</small>Selu, amika!</div>
      <div class="balao b2"><small>tarku</small>Ta, dos!</div>
      <div class="balao b3"><small>solenne</small>Bonjoura, amie!</div>
      <div class="balao b4"><small>português</small>Olá, amigo!</div>
      <svg viewBox="0 0 400 430" width="100%" role="img" aria-label="Torre de Babel em miniatura, zigurate de tijolos com rampa espiral">
        <ellipse cx="200" cy="408" rx="180" ry="16" fill="#e2d2ae"/>
        <g stroke="#8a5a2b" stroke-width="2">
          <rect x="60" y="330" width="280" height="72" fill="#d9a05b"/>
          <rect x="88" y="262" width="224" height="70" fill="#e0aa63"/>
          <rect x="116" y="198" width="168" height="66" fill="#d9a05b"/>
          <rect x="142" y="140" width="116" height="60" fill="#e0aa63"/>
          <rect x="164" y="92" width="72" height="50" fill="#d9a05b"/>
          <path d="M186 92 L200 52 L214 92 Z" fill="#b03a2e"/>
        </g>
        <g stroke="#b97f3e" stroke-width="1.4">
          <path d="M60 354 H340 M60 378 H340 M88 286 H312 M88 310 H312 M116 220 H284 M116 242 H284 M142 160 H258 M142 180 H258"/>
          <path d="M110 330 V402 M160 330 V402 M210 330 V402 M260 330 V402 M300 330 V402 M130 262 V332 M185 262 V332 M240 262 V332 M285 262 V332 M160 198 V264 M205 198 V264 M248 198 V264"/>
        </g>
        <path d="M60 402 L340 330 L88 262 L312 198 L142 140 L258 110" fill="none" stroke="#5b3a1e" stroke-width="5" stroke-linecap="round" opacity=".55"/>
        <g fill="#5b3a1e">
          <rect x="188" y="356" width="24" height="46" rx="11"/>
          <rect x="128" y="282" width="16" height="26" rx="8"/><rect x="256" y="282" width="16" height="26" rx="8"/>
          <rect x="192" y="216" width="16" height="26" rx="8"/>
          <rect x="192" y="156" width="15" height="24" rx="7"/>
          <rect x="193" y="104" width="14" height="22" rx="7"/>
        </g>
        <circle cx="200" cy="46" r="5" fill="#c98a2d"/>
      </svg>
      <p style="text-align:center;font-style:italic;color:#8a6a42;margin:4px 0 0">
      Cada andar fala uma língua; a rampa é o conceito-pivô.</p>
    </div>

    <div class="tabua">
      <h2>Tábua de tradução</h2>
      <div class="linha">
        <div class="campo"><label>De
          <select id="de"><option value="pt">português</option><option value="velmira">velmira (fictícia)</option>
          <option value="tarku">tarku (fictícia)</option><option value="solenne">solenne (fictícia)</option></select></label></div>
        <div class="campo"><label>Para
          <select id="para"><option value="velmira">velmira (fictícia)</option><option value="pt">português</option>
          <option value="tarku">tarku (fictícia)</option><option value="solenne">solenne (fictícia)</option></select></label></div>
        <div class="campo"><label>Contexto (desambigua)
          <input type="text" id="contexto" placeholder="fruta, dinheiro, barco…"></label></div>
      </div>
      <label style="display:block;margin-top:12px">Frase (só palavrinhas do dicionário)
        <textarea id="texto">Olá amigo, eu vejo a lua e a estrela</textarea></label>
      <div style="margin-top:14px"><button id="traduzir" type="button">Traduzir na torre</button></div>
      <div class="erro" id="erro"></div>
      <div class="resultado" id="resultado" hidden>
        <div class="traducao" id="traducao"></div>
        <div class="confianca">confiança geral <b id="conf"></b>
          <div class="barra"><i id="barra"></i></div></div>
        <table><thead><tr><th>original</th><th>tradução</th><th>situação</th><th>conf.</th></tr></thead>
        <tbody id="tokens"></tbody></table>
        <div class="nuance" id="nuances"></div>
      </div>
    </div>
  </div>
  <footer>ARA 990 · família 9xx Inteligência &amp; Pesquisa · local e privado, sem rede, sem telemetria.</footer>
</div>
<script>
const $ = id => document.getElementById(id);
async function traduzir(){
  $("erro").textContent = "";
  const corpo = {texto: $("texto").value, de: $("de").value, para: $("para").value,
                 contexto: $("contexto").value.trim() || null};
  try{
    const r = await fetch("/api/traduzir", {method:"POST",
      headers:{"Content-Type":"application/json"}, body: JSON.stringify(corpo)});
    const d = await r.json();
    if(!r.ok){ $("erro").textContent = "erro: " + (d.erro || r.status); return; }
    $("resultado").hidden = false;
    $("traducao").textContent = d.traducao;
    $("conf").textContent = d.confianca_geral.toFixed(2).replace(".", ",");
    $("barra").style.width = (d.confianca_geral*100) + "%";
    $("barra").style.background = d.confianca_geral >= .9 ? "#2e6f5e" :
      (d.confianca_geral >= .7 ? "#c98a2d" : "#b03a2e");
    $("tokens").innerHTML = d.tokens.map(t =>
      `<tr><td>${t.original}</td><td>${t.traducao}</td>` +
      `<td class="${t.situacao.startsWith("ambigua") && t.situacao==="ambigua" ? "amb" :
        (t.situacao==="desconhecida" ? "des" : "")}">${t.situacao}` +
      `${t.alternativas && t.alternativas.length ? " (ou " + t.alternativas.join(", ") + ")" : ""}</td>` +
      `<td>${t.confianca.toFixed(2).replace(".", ",")}</td></tr>`).join("");
    $("nuances").textContent = d.nuances.length ? "Nuance: " + d.nuances.join(" · ") : "";
  }catch(e){ $("erro").textContent = "erro de rede local: " + e; }
}
$("traduzir").addEventListener("click", traduzir);
traduzir();
</script>
</body>
</html>
"""
