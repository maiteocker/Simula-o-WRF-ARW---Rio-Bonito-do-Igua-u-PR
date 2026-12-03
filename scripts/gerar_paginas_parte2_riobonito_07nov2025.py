# -*- coding: utf-8 -*-
"""Gera index.html (GitHub Pages, Parte 1 + Parte 2) e apresentacao_parte2.html
para o caso Rio Bonito do Iguaçu – PR (07/11/2025), lendo dados/metricas_wrf_riobonito_07nov2025.json.
O estilo (CSS) é o mesmo do caso de referência Piraí do Sul."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
W = json.loads((BASE / "dados/metricas_wrf_riobonito_07nov2025.json").read_text(encoding="utf-8"))
T = {r["variavel"]: r for r in W["tabela_maximos"]}
SLUG = "riobonito_07nov2025"
CITY = "Rio Bonito do Iguaçu"


def f(v, d=1):
    s = f"{float(v):.{d}f}".replace(".", ",")
    return s


PICO = W["it_pico"][11:16]
ALVO = W["it_alvo"][11:16]
COORD = f"{f(W['city_lat'],3)}°, {f(W['city_lon'],3)}°"

CSS_INDEX = """
:root { --bg:#0b132b; --card:#131e3a; --border:#2e4066; --txt:#f8fafc; --muted:#94a3b8; --cyan:#38bdf8; --amber:#fbbf24; --rose:#f87171; --emerald:#34d399; }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--txt); font:16px/1.6 system-ui,sans-serif; }
main { max-width:1240px; margin:0 auto; padding:24px 18px 60px; }
.hero { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:26px 28px; }
.badge { color:var(--cyan); font-weight:700; font-size:13px; letter-spacing:.04em; }
h1 { margin:6px 0 10px; font-size:30px; }
h2 { color:var(--cyan); border-bottom:2px solid var(--border); padding-bottom:6px; }
h3 { color:var(--amber); }
section { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:20px 26px; margin-top:22px; }
.kpis { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:16px 0; }
.kpi { background:#0f172a; border:1px solid var(--border); border-radius:10px; padding:12px; display:flex; flex-direction:column; }
.kpi span { color:var(--muted); font-size:13px; } .kpi b { font-size:22px; color:var(--amber); } .kpi small { color:var(--txt); }
.links { display:flex; flex-wrap:wrap; gap:8px; }
.links a { background:#1e293b; border:1px solid var(--border); border-radius:8px; padding:6px 12px; color:var(--txt); text-decoration:none; font-size:14px; }
.links a.destaque { border-color:var(--amber); color:var(--amber); }
.grid2 { display:grid; grid-template-columns:1fr 1fr; gap:16px; }
.grid4 { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; }
figure { margin:0; background:#0f172a; border:1px solid var(--border); border-radius:10px; padding:8px; }
figure img { width:100%; border-radius:6px; display:block; }
figcaption { font-size:13px; color:var(--muted); margin-top:6px; }
code { background:#0f172a; color:var(--amber); padding:1px 5px; border-radius:4px; }
table { width:100%; border-collapse:collapse; font-size:14px; margin-top:10px; }
th, td { border:1px solid var(--border); padding:6px 8px; text-align:left; vertical-align:top; }
th { background:#1e293b; color:var(--cyan); }
.destaque-box { background:#0f172a; border-left:4px solid var(--amber); padding:12px 16px; border-radius:6px; margin-bottom:12px; }
.abas { display:flex; flex-wrap:wrap; gap:6px; margin:8px 0; }
.btn3d { background:#1e293b; color:var(--txt); border:1px solid var(--border); border-radius:6px; padding:5px 10px; cursor:pointer; }
.btn3d.ativo { border-color:var(--amber); color:var(--amber); }
iframe { width:100%; height:640px; border:1px solid var(--border); border-radius:10px; background:#fff; }
a { color:var(--cyan); }
li { margin-bottom:6px; }
@media (max-width:900px) { .kpis, .grid2, .grid4 { grid-template-columns:1fr; } }
"""

pdf2 = f"apresentacao/apresentacao_wrf_{SLUG}.pdf"
pptx2 = f"apresentacao/apresentacao_wrf_{SLUG}.pptx"
nml_in = f"rodadas/r1_{SLUG}/namelist.input"

rows_tab = "\n".join(
    f'            <tr><td><code>{r["variavel"]}</code> — {r["nome"].split(" (")[0]}</td>'
    f'<td style="text-align:right"><b>{f(r["max_g_kg"],3)}</b></td><td style="text-align:right">{f(r["altura_km"],2)}</td>'
    f'<td style="text-align:right">{f(r["temperatura_C"],1)}</td><td style="text-align:right">{f(r["pressao_hPa"],1)}</td>'
    f'<td style="text-align:right">{f(r["limiar_g_kg"],2)}</td></tr>'
    for r in W["tabela_maximos"])

figs3d = "\n".join(
    f'      <figure><img src="figuras/3d_{v}.png" alt="3D {v}"><figcaption>{T[v]["nome"]} ≥ {f(T[v]["limiar_g_kg"],2)} g/kg — máx {f(T[v]["max_g_kg"],3)} g/kg a {f(T[v]["altura_km"],2)} km</figcaption></figure>'
    for v in ["QCLOUD", "QRAIN", "QICE", "QSNOW", "QGRAUP", "QHAIL", "SLW"])
btns = "\n".join(f'      <button type="button" onclick="troca3d(\'{v}\', this)" class="btn3d">{v}</button>'
                 for v in ["QCLOUD", "QRAIN", "QICE", "QSNOW", "QGRAUP", "QHAIL", "SLW"])

index = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>WRF-ARW 07/11/2025 — {CITY} / PR (FSC7116)</title>
<style>{CSS_INDEX}</style>
</head>
<body>
<main>
  <div class="hero">
    <span class="badge">UFSC • FSC7116 Meteorologia de Mesoescala • Seminário Final (Parte 1: Sondagens + Parte 2: WRF-ARW 3D)</span>
    <h1>Simulação WRF-ARW — {CITY} / PR (07/11/2025)</h1>
    <p>Estudo numérico em convecção explícita (<code>18 / 6 / 2 km</code>) com esquema <b>Milbrandt-Yau 2 momentos</b> (<code>mp_physics = 9</code>) centrado em <b>{CITY} – PR</b> (<code>{COORD}</code>), entre <b>07/11 06Z</b> e <b>08/11 06Z</b> (<code>24 h</code>).</p>
    <div class="kpis">
      <div class="kpi"><span>Pico REFL_10CM ({PICO}Z 08/11)</span><b>{f(W['refl_max_pico_dbz'],1)} dBZ</b><small>a {f(W['refl_max_pico_dist_city_km'],1)} km ao N da cidade</small></div>
      <div class="kpi"><span>Ascendente Máxima (W)</span><b>{f(W['w_max_stag_ms'],1)} m/s</b><small>centro de massa: {f(W['w_max_pico_ms'],2)} m/s ({f(W['w_max_pico_dist_city_km'],1)} km)</small></div>
      <div class="kpi"><span>QGRAUP / QHAIL / SLW</span><b>{f(T['QGRAUP']['max_g_kg'],2)} / {f(T['QHAIL']['max_g_kg'],2)} / {f(T['SLW']['max_g_kg'],2)}</b><small>máximos em g/kg no d03 (2 km)</small></div>
      <div class="kpi"><span>Chuva / HAILCAST Solo</span><b>{f(W['chuva_acumulada_max_mm'],1)} mm / {f(W['hail_max_d03_mm'],1)} mm</b><small>na cidade: {f(W['chuva_acumulada_city_mm'],1)} mm / {f(W['hail_max_city_mm'],1)} mm</small></div>
    </div>
    <div class="links">
      <a class="destaque" href="apresentacao_parte1.html">Parte 1: Sondagens &amp; Emanuel (Web)</a>
      <a class="destaque" href="apresentacao/apresentacao_meso_{SLUG}.pdf">Parte 1: Defesa 20 min (PDF)</a>
      <a href="apresentacao/apresentacao_parte1_lab_{SLUG}.pdf">Parte 1: Laboratório (PDF)</a>
      <a class="destaque" href="{pdf2}">Parte 2: Slides WRF (PDF)</a>
      <a href="{pptx2}">Parte 2: Slides (.pptx)</a>
      <a href="apresentacao_parte2.html">Parte 2: Web Interativa</a>
      <a href="Seminario_plot_sounding_{SLUG}.ipynb">Notebook Parte 1 (.ipynb)</a>
      <a href="wps/namelist.wps">namelist.wps</a>
      <a href="{nml_in}">namelist.input</a>
    </div>
  </div>

  <section>
    <h2>0. Conexão com a Parte 1: Radiossondagens de Foz do Iguaçu (SBFI 83827) &amp; Emanuel (1994)</h2>
    <p>O diagnóstico observacional dos três regimes na estação de radiossondagem mais próxima (<b>Foz do Iguaçu — Cataratas, SBFI 83827</b>, <code>-25,51°, -54,58°</code>, <code>180 m</code>) está em <a href="apresentacao_parte1.html">apresentacao_parte1.html</a>, na <a href="apresentacao/apresentacao_meso_{SLUG}.pdf">Defesa Oral de 20 min (PDF)</a> e na <a href="apresentacao/apresentacao_parte1_lab_{SLUG}.pdf">Apresentação 1 de Laboratório (PDF)</a>:</p>
    <ul>
      <li><b>1. Regime Estável (<code>06/11/2025 12Z</code>):</b> <code>MUCAPE = 0,0 J/kg</code>, <code>PW = 18,3 mm</code>, <code>K = 3,5 °C</code>, <code>Showalter = 13,1 K</code>.</li>
      <li><b>2. Regime Neutro — dia do evento (<code>07/11/2025 12Z</code>):</b> <code>MUCAPE = 341,1 J/kg</code>, <code>PW = 46,5 mm</code>, <code>K = 37,8 °C</code>, cisalhamento 0–6 km <code>30,8 m/s</code> e <b>SRH 0–3 km = −574,8 m²/s²</b> (forte potencial rotacional).</li>
      <li><b>3. Regime Instável (<code>05/11/2025 00Z</code>):</b> <code>MUCAPE = 3299,2 J/kg</code>, <code>CAPE Emanuel Rev / Pseudo = 1889,4 / 3048,3 J/kg</code>, <code>PW = 42,5 mm</code>, cisalhamento 0–6 km <code>24,5 m/s</code>.</li>
    </ul>
    <div class="grid2" style="margin-top:12px;">
      <figure><img src="metpack/fig_3_soundings_complete_analysis.png" alt="Skew-T SBFI 83827"><figcaption>Comparação Skew-T dos três regimes em Foz do Iguaçu (SBFI 83827).</figcaption></figure>
      <figure><img src="metpack/fig_3_soundings_emanuel_matrices.png" alt="Matrizes de Emanuel SBFI 83827"><figcaption>Matrizes 2D de Kerry Emanuel (1994): Reversível vs Pseudoadiabático.</figcaption></figure>
    </div>
  </section>

  <section>
    <h2>1. O Caso Estudado e Contexto de Mesoescala</h2>
    <div class="destaque-box"><b>Episódio de 07/11/2025 ({CITY} – PR):</b> simulação de <code>24 h</code> (<code>{W['inicio_utc'].replace('_',' ')}</code> a <code>{W['fim_utc'].replace('_',' ')} UTC</code>) no VLab/UFSC com <code>{W['wrf_version']}</code> em <code>{W['np_mpi']}</code> núcleos MPI, forçada por ERA5 (3 h), para diagnosticar correntes ascendentes explícitas, água super-resfriada (<code>SLW</code>), graupel (<code>QGRAUP</code>), granizo (<code>QHAIL</code>) e granizo no solo (<code>HAILCAST</code>).</div>
    <ul>
      <li><b>Região-alvo:</b> {CITY} (<code>{COORD}</code>), centro-sul/sudoeste do Paraná, no Terceiro Planalto, centro dos três domínios.</li>
      <li><b>Horário-alvo (<code>07/11 {ALVO} UTC</code>):</b> máximo de <b>{f(W['refl_max_alvo_dbz'],2)} dBZ</b> no <code>d03</code>, a {f(W['refl_max_alvo_dist_city_km'],1)} km da cidade.</li>
      <li><b>Pico do evento simulado (<code>08/11 {PICO} UTC</code>):</b> <b>{f(W['refl_max_pico_dbz'],2)} dBZ</b> e <b>W = {f(W['w_max_stag_ms'],2)} m/s</b> no norte do <code>d03</code>.</li>
    </ul>
  </section>

  <section>
    <h2>2. Domínios Aninhados (WPS) e Configuração Física Justificada</h2>
    <div class="grid2">
      <figure><img src="figuras/dominios.png" alt="Domínios WRF 18/6/2 km"><figcaption>Aninhamento triplo Lambert (<code>18 / 6 / 2 km</code>; <code>58×58</code>, <code>79×79</code> e <code>97×97</code> pontos) centrado em {CITY} (<code>{COORD}</code>).</figcaption></figure>
      <figure><img src="figuras/serie_temporal.png" alt="Série temporal d03"><figcaption>Evolução no <code>d03</code> entre <code>07/11 06Z</code> e <code>08/11 06Z</code>: <code>REFL_10CM</code>, <code>W</code>, <code>QGRAUP</code> e <code>QHAIL</code> (pico às <code>{PICO} UTC</code> de 08/11).</figcaption></figure>
    </div>
    <h3>Tabela de Configuração e Justificativas (<code>r1_{SLUG}</code>)</h3>
    <table>
      <thead><tr><th>Componente</th><th>Opção na <code>namelist</code></th><th>Justificativa Física e Numérica</th></tr></thead>
      <tbody>
        <tr><td><b>Modelo / Ambiente</b></td><td><code>{W['wrf_version']}</code> • <code>{W['np_mpi']}</code> núcleos MPI</td><td>VLab/UFSC; conclusão com <code>SUCCESS COMPLETE WRF</code>.</td></tr>
        <tr><td><b>Dados de Entrada / Janela</b></td><td><b>ERA5</b> 3-horário (<code>interval_seconds = 10800</code>)<br><code>07/11 06Z</code> → <code>08/11 06Z</code> (<code>24 h</code>)</td><td>{W['era5_source']}; <code>38</code> níveis metgrid e <code>4</code> de solo; saídas de <code>15 min</code> no <code>d03</code> (<code>{W['horarios_d03_total']}</code> horários).</td></tr>
        <tr><td><b>Domínios</b></td><td><code>max_dom = 3</code> (razão <code>1:3</code>)<br><code>18 / 6 / 2 km</code> • <code>45</code> níveis até <code>50 hPa</code></td><td><code>d01</code> ~1.026 km, <code>d02</code> ~468 km, <code>d03</code> ~192 km (<code>97×97</code>) resolvendo explicitamente as tempestades.</td></tr>
        <tr><td><b>Microfísica</b></td><td><code>mp_physics = 9, 9, 9</code> (Milbrandt-Yau 2 momentos)</td><td>Prevê razão de mistura e concentração numérica, separando graupel e granizo.</td></tr>
        <tr><td><b>Cumulus</b></td><td><code>cu_physics = 3, 0, 0</code></td><td>Grell-Freitas apenas no <code>d01</code>; desligado em <code>d02</code>/<code>d03</code> (convecção explícita).</td></tr>
        <tr><td><b>CLP e Superfície</b></td><td>YSU (1) • MM5 (1) • Noah LSM (2)</td><td>Mistura na camada limite e fluxos superfície–atmosfera.</td></tr>
        <tr><td><b>Radiação e Diagnósticos</b></td><td>RRTMG (4/4) • <code>do_radar_ref = 1</code> • <code>hailcast_opt = 0,0,1</code></td><td><code>icloud = 1</code>, <code>REFL_10CM</code> e <code>HAILCAST_DIAM_MAX</code> no <code>d03</code>.</td></tr>
        <tr><td><b>Passo de Tempo</b></td><td><code>use_adaptive_time_step = .true.</code> • <code>time_step = 90</code> • <code>target_cfl = 1.2</code></td><td>Estabilidade numérica com ascendentes acima de <code>40 m/s</code>.</td></tr>
      </tbody>
    </table>
  </section>

  <section>
    <h2>3. Visualização 3D por Hidrometeoro (<code>z = (PH + PHB)/9,81</code>)</h2>
    <p>Figuras 3D no pico convectivo (<b>{W['it_pico'].replace('_',' ')} UTC</b>), exagero vertical 3×, mesmo ângulo, cores fixas e limiares explícitos.</p>
    <div class="grid4">
{figs3d}
      <figure><img src="figuras/3d_todos.png" alt="3D Todos"><figcaption>Todos os campos combinados em 3D + SLW</figcaption></figure>
    </div>
    <h3>Explorador 3D Interativo (Plotly Isosurface)</h3>
    <div class="abas">
      <button type="button" onclick="troca3d('todos', this)" class="btn3d ativo">Todos + SLW</button>
{btns}
    </div>
    <iframe id="frame3d" src="3d/todos.html" title="Hidrometeoros 3D Interativos"></iframe>
  </section>

  <section>
    <h2>4. Corte Vertical e Tabela Auditada dos Hidrometeoros ({PICO} UTC)</h2>
    <div class="grid2">
      <figure><img src="figuras/corte_vertical.png" alt="Corte vertical"><figcaption>Corte no núcleo de <code>W</code> máx (<b>{f(W['w_max_pico_ms'],2)} m/s</b> no centro de massa) com isotermas de <b>0 °C</b> (<code>{f(W['isoterma_0C_pico_nucleo_km'],2)} km</code>), <b>−20 °C</b> (<code>{f(W['isoterma_m20C_pico_nucleo_km'],2)} km</code>) e <b>−40 °C</b> (<code>{f(W['isoterma_m40C_pico_nucleo_km'],2)} km</code>).</figcaption></figure>
      <div><table>
          <thead><tr><th>Hidrometeoro</th><th style="text-align:right">Máx (g/kg)</th><th style="text-align:right">z (km)</th><th style="text-align:right">T (°C)</th><th style="text-align:right">P (hPa)</th><th style="text-align:right">Limiar 3D</th></tr></thead>
          <tbody>
{rows_tab}
          </tbody>
      </table></div>
    </div>
  </section>

  <section>
    <h2>5. Refletividade Composta, Precipitação e HAILCAST</h2>
    <div class="grid2">
      <figure><img src="figuras/refletividade.png" alt="Refletividade composta"><figcaption><code>REFL_10CM</code> máxima na coluna em <code>07/11 {ALVO} UTC</code> (<b>{f(W['refl_max_alvo_dbz'],1)} dBZ</b>) e no pico em <code>08/11 {PICO} UTC</code> (<b>{f(W['refl_max_pico_dbz'],2)} dBZ</b> a {f(W['refl_max_pico_dist_city_km'],1)} km da cidade).</figcaption></figure>
      <figure><img src="figuras/chuva_granizo_d03.png" alt="Chuva e HAILCAST"><figcaption>Chuva acumulada (máx <b>{f(W['chuva_acumulada_max_mm'],2)} mm</b>; cidade <b>{f(W['chuva_acumulada_city_mm'],2)} mm</b>) e <code>HAILCAST_DIAM_MAX</code> (máx <b>{f(W['hail_max_d03_mm'],2)} mm</b>; cidade <b>{f(W['hail_max_city_mm'],2)} mm</b>).</figcaption></figure>
    </div>
    <table>
      <thead><tr><th>Diagnóstico no <code>d03</code></th><th>Máximo do <code>d03</code></th><th>{CITY} (<code>{COORD}</code>)</th></tr></thead>
      <tbody>
        <tr><td><code>REFL_10CM</code> ({PICO}Z)</td><td><b>{f(W['refl_max_pico_dbz'],2)} dBZ</b> em <code>({f(W['refl_max_pico_lat'],3)}°, {f(W['refl_max_pico_lon'],3)}°)</code></td><td>a <b>{f(W['refl_max_pico_dist_city_km'],1)} km</b> (núcleo ao norte)</td></tr>
        <tr><td><code>W</code> ({PICO}Z)</td><td><b>{f(W['w_max_stag_ms'],2)} m/s</b> ({f(W['w_max_pico_ms'],2)} m/s massa) em <code>({f(W['w_max_pico_lat'],3)}°, {f(W['w_max_pico_lon'],3)}°)</code></td><td>a <b>{f(W['w_max_pico_dist_city_km'],1)} km</b> (núcleo a NNO)</td></tr>
        <tr><td>Isoterma de 0 °C ({PICO}Z)</td><td><b>{f(W['isoterma_0C_pico_nucleo_km'],2)} km</b> no núcleo de W máx</td><td><b>{f(W['isoterma_0C_city_pico_km'],2)} km</b></td></tr>
        <tr><td>Chuva acumulada (24 h)</td><td><b>{f(W['chuva_acumulada_max_mm'],2)} mm</b> em <code>({f(W['chuva_acumulada_max_lat'],3)}°, {f(W['chuva_acumulada_max_lon'],3)}°)</code></td><td><b>{f(W['chuva_acumulada_city_mm'],2)} mm</b></td></tr>
        <tr><td><code>HAILCAST_DIAM_MAX</code></td><td><b>{f(W['hail_max_d03_mm'],2)} mm</b> em <code>({f(W['hail_max_lat'],3)}°, {f(W['hail_max_lon'],3)}°)</code></td><td><b>{f(W['hail_max_city_mm'],2)} mm</b></td></tr>
      </tbody>
    </table>
  </section>

  <section>
    <h2>6. Análise Física, Limitações e Reprodutibilidade</h2>
    <ul>
      <li><b>Deslocamento espaço-temporal:</b> o pico simulado ocorreu às <code>{PICO} UTC</code> de 08/11 (~3,5 h após o horário-alvo de <code>{ALVO} UTC</code>) e ~59–67 km ao N/NNO da cidade, refletindo a sensibilidade da iniciação convectiva ao ERA5 3-horário.</li>
      <li><b>Acreção de SLW e graupel/granizo:</b> ascendentes de <code>{f(W['w_max_stag_ms'],2)} m/s</code> produziram <b>{f(T['SLW']['max_g_kg'],3)} g/kg</b> de SLW a <code>{f(T['SLW']['altura_km'],2)} km</code> (<code>{f(T['SLW']['temperatura_C'],1)} °C</code>), <b>{f(T['QGRAUP']['max_g_kg'],3)} g/kg</b> de graupel a <code>{f(T['QGRAUP']['altura_km'],2)} km</code> e <b>{f(T['QHAIL']['max_g_kg'],3)} g/kg</b> de granizo a <code>{f(T['QHAIL']['altura_km'],2)} km</code> (<code>{f(T['QHAIL']['temperatura_C'],1)} °C</code>).</li>
      <li><b>Fusão vs sobrevivência:</b> com isoterma de 0 °C a <code>{f(W['isoterma_0C_city_pico_km'],2)} km</code> na cidade e <code>{f(W['isoterma_0C_pico_nucleo_km'],2)} km</code> no núcleo, a longa camada quente funde o granizo; apenas o núcleo mais vigoroso gerou <code>{f(W['hail_max_d03_mm'],2)} mm</code> no solo, e o HAILCAST foi <code>{f(W['hail_max_city_mm'],2)} mm</code> na cidade.</li>
      <li><b>Convecção explícita e Emanuel (1994):</b> a carga de chuva (<code>{f(T['QRAIN']['max_g_kg'],3)} g/kg</code>), graupel e granizo modula a flutuabilidade como no processo reversível; o esquema de 2 momentos (<code>D⁶</code>) amplifica picos de refletividade ({f(W['refl_max_pico_dbz'],1)} dBZ).</li>
    </ul>
    <h3>Arquivos de Configuração, Scripts e Reprodutibilidade</h3>
    <div class="links">
      <a href="wps/namelist.wps">wps/namelist.wps</a>
      <a href="{nml_in}">rodadas/.../namelist.input</a>
      <a href="dados/metricas_wrf_{SLUG}.json">dados/metricas_wrf_{SLUG}.json</a>
      <a href="dados/tabela_maximos.csv">dados/tabela_maximos.csv</a>
      <a href="scripts/gerar_apresentacao_wrf_{SLUG}.py">scripts/gerar_apresentacao_wrf_{SLUG}.py</a>
      <a href="{pdf2}">apresentacao_wrf_{SLUG}.pdf</a>
    </div>
  </section>
</main>
<script>
function troca3d(nome, btn) {{
  document.getElementById('frame3d').src = '3d/' + nome + '.html';
  document.querySelectorAll('.btn3d').forEach(b => b.classList.remove('ativo'));
  btn.classList.add('ativo');
}}
</script>
</body>
</html>
"""
(BASE / "index.html").write_text(index, encoding="utf-8")

# ---------------- apresentacao_parte2.html ----------------
CSS_P2 = """
:root { --bg:#0b132b; --card:#131e3a; --border:#2e4066; --txt:#f8fafc; --muted:#94a3b8; --cyan:#38bdf8; --amber:#fbbf24; }
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--txt); font:17px/1.5 system-ui,sans-serif; }
.barra { position:sticky; top:0; display:flex; align-items:center; gap:10px; padding:10px 18px; background:var(--card); border-bottom:1px solid var(--border); }
.barra .titulo { font-weight:700; margin-right:auto; color:var(--cyan); }
.barra button, .barra a { font:inherit; font-size:14px; color:var(--txt); background:#1e293b; border:1px solid var(--border); border-radius:6px; padding:5px 11px; cursor:pointer; text-decoration:none; }
main { max-width:1240px; margin:16px auto; padding:0 16px; }
.slide { background:var(--card); border:1px solid var(--border); border-radius:12px; padding:22px 26px; min-height:78vh; display:flex; flex-direction:column; gap:14px; }
.slide[hidden] { display:none; }
header { display:flex; justify-content:space-between; border-bottom:2px solid var(--cyan); padding-bottom:10px; }
.num { margin:0; color:var(--amber); font-weight:700; font-size:14px; }
h2 { margin:2px 0 0; font-size:26px; }
.tempo { color:var(--amber); font-weight:700; }
.duas { display:grid; grid-template-columns:1fr 1.15fr; gap:20px; align-items:center; }
figure { margin:0; background:#0f172a; border:1px solid var(--border); border-radius:8px; padding:10px; }
figure img { width:100%; border-radius:6px; display:block; }
figcaption { font-size:13.5px; color:var(--muted); margin-top:6px; }
code { background:#0f172a; padding:2px 5px; border-radius:4px; color:var(--amber); }
a { color:var(--cyan); }
"""
slides = [
    ("O Caso Estudado: " + CITY + " / PR (07/11/2025)", "00 a 02", [
        f"<b>Alvo:</b> {CITY} – PR (<code>{COORD}</code>), centro dos domínios.",
        f"<b>Janela WRF V4.6.0:</b> <code>07/11 06Z → 08/11 06Z</code> (<code>24 h</code>) em <code>{W['np_mpi']}</code> núcleos MPI (<code>SUCCESS COMPLETE WRF</code>).",
        f"<b>Pico (d03, 2 km):</b> <code>08/11 {PICO} UTC</code> com <b>{f(W['refl_max_pico_dbz'],2)} dBZ</b> e <b>W = {f(W['w_max_stag_ms'],2)} m/s</b>."],
     "figuras/dominios.png", "Domínios aninhados 18 / 6 / 2 km centrados na cidade."),
    ("Contexto do Evento e Ligação com a Parte 1", "02 a 04", [
        "<b>SBFI 83827 (07/11 12Z):</b> <code>PW = 46,5 mm</code>, shear 0–6 km <code>30,8 m/s</code>, <b>SRH 0–3 km −574,8 m²/s²</b>; em 05/11 00Z <code>MUCAPE = 3299 J/kg</code>.",
        f"<b>Evolução:</b> <code>{f(W['refl_max_alvo_dbz'],1)} dBZ</code> às <code>{ALVO} UTC</code> intensificando até <code>{f(W['refl_max_pico_dbz'],2)} dBZ</code> às <code>{PICO} UTC</code> (08/11).",
        f"<b>Isoterma 0 °C ({PICO}Z):</b> <code>{f(W['isoterma_0C_city_pico_km'],2)} km</code> na cidade e <code>{f(W['isoterma_0C_pico_nucleo_km'],2)} km</code> no núcleo de W máx."],
     "figuras/dominios.png", "Altimetria e posicionamento das grades aninhadas."),
    ("Grade e Domínios Aninhados (WPS)", "04 a 06", [
        "<b>d01 (18 km, 58×58):</b> escala sinótica, contorno ERA5 3-horário.",
        "<b>d02 (6 km, 79×79):</b> oeste/centro-sul do PR e oeste de SC.",
        "<b>d03 (2 km, 97×97):</b> convecção explícita, <code>45</code> níveis η até <code>50 hPa</code>, saídas de <code>15 min</code>."],
     "figuras/dominios.png", "Aninhamento Lambert 1:3 (~96 km de folga no d03)."),
    ("Física Escolhida (namelist.input)", "06 a 08", [
        "<b>Microfísica (mp_physics = 9):</b> Milbrandt-Yau 2 momentos separando <code>QGRAUP</code> e <code>QHAIL</code>.",
        "<b>Cumulus (cu_physics = 3, 0, 0):</b> Grell-Freitas só no d01.",
        "<b>CLP / Radiação / Diagnósticos:</b> YSU, MM5, Noah, RRTMG, <code>do_radar_ref = 1</code>, <code>hailcast_opt = 0,0,1</code>, passo adaptativo."],
     "figuras/serie_temporal.png", "Evolução de REFL_10CM, W, QGRAUP e QHAIL no d03."),
    ("Hidrometeoros 3D (z = (PH + PHB)/9,81)", "08 a 11", [
        f"Isosuperfícies 3D às <code>{PICO} UTC</code> de 08/11 (exagero vertical 3×, limiares fixos).",
        f"<code>SLW</code> ({f(T['SLW']['max_g_kg'],2)} g/kg), <code>QHAIL</code> ({f(T['QHAIL']['max_g_kg'],2)} g/kg), <code>QGRAUP</code> ({f(T['QGRAUP']['max_g_kg'],2)} g/kg) e bigorna de <code>QICE</code>/<code>QSNOW</code> (até {f(T['QSNOW']['altura_km'],2)} km)."],
     "figuras/3d_todos.png", "Todos os hidrometeoros + SLW (interativo em 3d/*.html)."),
    (f"Corte Vertical e Máximos ({PICO}Z)", "11 a 13", [
        f"<b>QGRAUP máx:</b> <code>{f(T['QGRAUP']['max_g_kg'],3)} g/kg</code> a <code>{f(T['QGRAUP']['altura_km'],2)} km</code> (<code>{f(T['QGRAUP']['temperatura_C'],1)} °C</code>).",
        f"<b>SLW máx:</b> <code>{f(T['SLW']['max_g_kg'],3)} g/kg</code> a <code>{f(T['SLW']['altura_km'],2)} km</code> (<code>{f(T['SLW']['temperatura_C'],1)} °C</code>).",
        f"<b>QHAIL máx:</b> <code>{f(T['QHAIL']['max_g_kg'],3)} g/kg</code> a <code>{f(T['QHAIL']['altura_km'],2)} km</code> (<code>{f(T['QHAIL']['temperatura_C'],1)} °C</code>); <b>QRAIN máx:</b> <code>{f(T['QRAIN']['max_g_kg'],3)} g/kg</code>."],
     "figuras/corte_vertical.png", "Corte no núcleo de W máx com isotermas de 0, −20 e −40 °C."),
    (f"Refletividade Composta ({ALVO}Z vs {PICO}Z)", "13 a 15", [
        f"<b>07/11 {ALVO} UTC:</b> máx <b>{f(W['refl_max_alvo_dbz'],2)} dBZ</b> a {f(W['refl_max_alvo_dist_city_km'],1)} km da cidade.",
        f"<b>08/11 {PICO} UTC:</b> máx <b>{f(W['refl_max_pico_dbz'],2)} dBZ</b> a <code>{f(W['refl_max_pico_dist_city_km'],1)} km</code> ao N, com <code>W = {f(W['w_max_stag_ms'],2)} m/s</code>."],
     "figuras/refletividade.png", "REFL_10CM máxima na coluna nos dois horários."),
    ("Precipitação Acumulada e HAILCAST", "15 a 17", [
        f"<b>Chuva (24 h):</b> máx <b>{f(W['chuva_acumulada_max_mm'],2)} mm</b> no d03; <b>{f(W['chuva_acumulada_city_mm'],2)} mm</b> na cidade.",
        f"<b>HAILCAST_DIAM_MAX:</b> até <b>{f(W['hail_max_d03_mm'],2)} mm</b> no norte do d03 (<code>{f(W['hail_max_city_mm'],2)} mm</code> na cidade)."],
     "figuras/chuva_granizo_d03.png", "Acumulado de chuva e diâmetro máximo de granizo no solo."),
    ("Análise Física e Limitações", "17 a 19", [
        f"<b>Posição/fase:</b> núcleos extremos ~59–67 km ao N/NNO e ~3,5 h após o horário-alvo (ERA5 3 h).",
        f"<b>Acreção e fusão:</b> <code>SLW = {f(T['SLW']['max_g_kg'],2)} g/kg</code> alimenta graupel/granizo; camada quente até ~{f(W['isoterma_0C_city_pico_km'],1)} km funde as pedras — granizo ({f(W['hail_max_d03_mm'],2)} mm) só no núcleo mais forte.",
        "<b>2 momentos &amp; Emanuel:</b> dependência <code>D⁶</code> na refletividade e carga de hidrometeoros reduzindo a flutuabilidade."],
     "figuras/3d_SLW.png", "Água super-resfriada 3D (SLW ≥ 0,20 g/kg)."),
    ("Conclusões e Reprodutibilidade", "19 a 20", [
        f"Configuração 18/6/2 km documentada em <a href=\"wps/namelist.wps\"><code>namelist.wps</code></a> e <a href=\"{nml_in}\"><code>namelist.input</code></a>.",
        f"Página em <a href=\"index.html\">index.html</a>, slides em <a href=\"{pdf2}\">PDF</a> e cenas 3D em <code>3d/*.html</code>."],
     "figuras/3d_QHAIL.png", f"Núcleo 3D de granizo (QHAIL ≥ 0,10 g/kg) às {PICO} UTC."),
]
secs = []
for k, (tit, tempo, items, img, cap) in enumerate(slides, 1):
    hid = "" if k == 1 else " hidden"
    lis = "".join(f"<li>{x}</li>" for x in items)
    secs.append(f'  <section class="slide"{hid} id="s{k}"><header><div><p class="num">Slide {k}/10</p><h2>{k}/10 — {tit}</h2></div><p class="tempo">{tempo} min</p></header><div class="corpo"><div class="duas"><div><ul>{lis}</ul></div><figure><img src="{img}" alt="{tit}"><figcaption>{cap}</figcaption></figure></div></div></section>')
p2 = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Parte 2: WRF {CITY} – PR (07/11/2025)</title>
<style>{CSS_P2}</style>
</head>
<body>
<nav class="barra">
  <span class="titulo">FSC7116 — Parte 2: WRF {CITY} / PR (07/11/2025)</span>
  <button id="ant">◀ Anterior</button>
  <span id="ind">1 / 10</span>
  <button id="prox">Próximo ▶</button>
  <a href="apresentacao_parte1.html">Parte 1 (Sondagens)</a>
  <a href="{pdf2}">Slides PDF</a>
  <a href="index.html">Página GitHub Pages</a>
</nav>
<main>
{chr(10).join(secs)}
</main>
<script>
const slides = [...document.querySelectorAll('.slide')];
let i = 0;
function go(n) {{
  slides[i].hidden = true;
  i = (n + slides.length) % slides.length;
  slides[i].hidden = false;
  document.getElementById('ind').textContent = (i + 1) + ' / ' + slides.length;
}}
document.getElementById('ant').onclick = () => go(i - 1);
document.getElementById('prox').onclick = () => go(i + 1);
document.addEventListener('keydown', e => {{
  if (e.key === 'ArrowRight') go(i + 1);
  if (e.key === 'ArrowLeft') go(i - 1);
}});
</script>
</body>
</html>
"""
(BASE / "apresentacao_parte2.html").write_text(p2, encoding="utf-8")
print("HTML ok")
