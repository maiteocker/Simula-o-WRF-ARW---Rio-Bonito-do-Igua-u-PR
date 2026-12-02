# Rodada `r1_riobonito_07nov2025`

- **Caso:** Rio Bonito do Iguaçu – PR (`07/11/2025`) — Tornado F4 (~17:30 BRT / 20:30 UTC, ventos estimados entre 333 e 418 km/h, ~90% da área urbana atingida).
- **Ambiente:** Cluster **VLab (UFSC)**; `WRF-ARW V4.6.0`; **`16` núcleos MPI**.
- **Dados de entrada:** **ERA5** (`NSF NCAR ERA5 Open Data` via `era5_to_int`), a cada `3` h, janela `2025-11-07_06:00:00` a `2025-11-08_06:00:00` UTC (`24 h`).
- **Domínios:** `18 / 6 / 2 km` (`58×58`, `79×79`, `97×97`), `45` níveis até `50 hPa`, centrado em `(-25.491, -52.526)`.
- **Física:** `mp_physics = 9` (Milbrandt-Yau 2 momentos), `cu_physics = 3, 0, 0` (Grell-Freitas só no `d01`), `bl_pbl_physics = 1` (YSU), `sf_sfclay_physics = 1` (MM5), `sf_surface_physics = 2` (Noah LSM), `ra_lw/sw = 4/4` (RRTMG), `do_radar_ref = 1`, `hailcast_opt = 0, 0, 1`, passo adaptativo (`target_cfl = 1.2`).
- **Terminou com SUCCESS?** **Sim** (`SUCCESS COMPLETE WRF`, `97` saídas no `d03`).
- **Alvo (`2025-11-07_20:30:10 UTC`) e Pico (`2025-11-08_00:00:00 UTC`):** alvo = `48,11 dBZ` (`115,4 km`); pico = `88,73 dBZ` (`58,9 km`), `W` máx = `41,61 m/s`, chuva máx = `89,21 mm` (cidade: `49,21 mm`), HAILCAST máx = `23,52 mm` (cidade: `0,00 mm`).

| Hidrometeoro | Máx (`g/kg`) | `z` (`km`) | `T` (`°C`) | `P` (`hPa`) | Limiar 3D |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Nuvem (QCLOUD) | `4,052` | `4,89` | `2,2` | `559,5` | `0,10` |
| Chuva (QRAIN) | `6,651` | `4,23` | `6,4` | `608,4` | `0,50` |
| Gelo (QICE) | `2,573` | `10,99` | `-34,4` | `248,4` | `0,05` |
| Neve (QSNOW) | `2,719` | `13,22` | `-58,9` | `174,9` | `0,10` |
| Graupel (QGRAUP) | `9,105` | `10,38` | `-31,3` | `270,2` | `0,50` |
| Granizo (QHAIL) | `8,067` | `5,53` | `-2,5` | `515,7` | `0,10` |
| Água super-resfriada (SLW) | `6,338` | `5,48` | `-1,2` | `520,4` | `0,20` |

- **Resultado em uma frase:** Atraso de ~3,5 h no pico convectivo máximo (00:00 UTC) e deslocamento de 58,9–66,6 km ao norte-noroeste da sede municipal (115,4 km no horário-alvo 20:30 UTC).
