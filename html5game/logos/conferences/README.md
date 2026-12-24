# College football conference logos

The [2026 color database](../../v2/conference-colors.json) covers 68 football conferences. Four historical marks support older names in the game. Each transparent 96 × 96 PNG has a one-pixel white outline. Display it with nearest-neighbor scaling.

## Look up a logo

Use a division and code together. For example, `FBS_MAC` identifies the Mid-American Conference and `D3_MAC` identifies the Middle Atlantic Conference. The `byUid` index follows [Conferences_CO.txt](../../v2/Conferences_CO.txt), including older IDs. D3 has no numeric IDs in that file. Independent teams have no conference mark and return `null`.

```js
const key = db.byUid[uid]
const saved = db.conferences[key]
const current = db.conferences[saved?.currentKey] ?? saved
const path = current ? db.logoRoot + current.logo : null
```

UID 36 retains Big South–OVC for historical displays. Its `currentKey` selects [Ohio Valley for 2026](https://csusports.com/news/2026/6/18/ovc-announces-return-to-traditional-football-branding-for-2026-season).

## Colors and sources

The primary and secondary hex codes are display choices for the game. The palette records solid colors from the source artwork, with gradient shades reduced for pixel art. A single-color mark uses white as a contrasting secondary, labeled `secondarySource: "outline"`. Guide references are included where available. A sampled hex value can differ from a published brand specification.

Each conference name links to the source artwork. Many Division II and III sources were located using the [SportsDataverse conference mark index](https://github.com/sportsdataverse/sdv-assets/blob/50c825c25ae1e25d3c218ae392d5f91243550d75/curated/conference_marks.csv). Logos belong to the respective conferences.

## FBS (10)

| Logo | Conference | Key | Primary | Secondary |
| :--: | --- | --- | --- | --- |
| ![ACC](FBS_ACC.png) | [Atlantic Coast Conference](https://theacc.com/images/logos/site/site.png) | `FBS_ACC` | `#013CA6` | `#A5A9AB` |
| ![AAC](FBS_AAC.png) | [American Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/151.png) | `FBS_AAC` | `#041E41` | `#E2231A` |
| ![B12](FBS_B12.png) | [Big 12 Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/4.png) | `FBS_B12` | `#000000` | `#FFFFFF` |
| ![B1G](FBS_B1G.png) | [Big Ten Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/5.png) | `FBS_B1G` | `#0085CA` | `#060606` |
| ![CUSA](FBS_CUSA.png) | [Conference USA](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/12.png) | `FBS_CUSA` | `#002539` | `#E91A46` |
| ![MAC](FBS_MAC.png) | [Mid-American Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/15.png) | `FBS_MAC` | `#0C2340` | `#009C4F` |
| ![MWC](FBS_MWC.png) | [Mountain West Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/17.png) | `FBS_MWC` | `#6A4C9E` | `#CDCDCD` |
| ![P12](FBS_P12.png) | [Pac-12 Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/9.png) | `FBS_P12` | `#000000` | `#FFFFFF` |
| ![SEC](FBS_SEC.png) | [Southeastern Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/8.png) | `FBS_SEC` | `#002D74` | `#FFD040` |
| ![SBC](FBS_SBC.png) | [Sun Belt Conference](https://sunbeltsports.org/images/logos/site/site.png) | `FBS_SBC` | `#0C2342` | `#F2A900` |

## FCS (13)

| Logo | Conference | Key | Primary | Secondary |
| :--: | --- | --- | --- | --- |
| ![BSKY](FCS_BSKY.png) | [Big Sky Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/20.png) | `FCS_BSKY` | `#005DAB` | `#6FCDE4` |
| ![CAA](FCS_CAA.png) | [Coastal Athletic Association](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/48.png) | `FCS_CAA` | `#002263` | `#2C6ABB` |
| ![IVY](FCS_IVY.png) | [Ivy League](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/22.png) | `FCS_IVY` | `#0F6A37` | `#FFFFFF` |
| ![MEAC](FCS_MEAC.png) | [Mid-Eastern Athletic Conference](https://meacsports.com/images/logos/site/site.png) | `FCS_MEAC` | `#342A7A` | `#FDBF57` |
| ![MVFC](FCS_MVFC.png) | [Missouri Valley Football Conference](https://valley-football.org/images/logos/site/site.png) | `FCS_MVFC` | `#00457C` | `#E51937` |
| ![NEC](FCS_NEC.png) | [Northeast Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/25.png) | `FCS_NEC` | `#006BA3` | `#FFFFFF` |
| ![OVC](FCS_OVC.png) | [Ohio Valley Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/26.png) | `FCS_OVC` | `#A61744` | `#231F20` |
| ![PAT](FCS_PAT.png) | [Patriot League](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/27.png) | `FCS_PAT` | `#003976` | `#FE000C` |
| ![PFL](FCS_PFL.png) | [Pioneer Football League](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/28.png) | `FCS_PFL` | `#AA7A59` | `#FFFFFF` |
| ![SCON](FCS_SCON.png) | [Southern Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/29.png) | `FCS_SCON` | `#003DA5` | `#FFFFFF` |
| ![SLND](FCS_SLND.png) | [Southland Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/30.png) | `FCS_SLND` | `#000000` | `#C2A553` |
| ![SWAC](FCS_SWAC.png) | [Southwestern Athletic Conference](https://a.espncdn.com/i/teamlogos/ncaa_conf/500/31.png) | `FCS_SWAC` | `#E01821` | `#000000` |
| ![UAC](FCS_UAC.png) | [United Athletic Conference](https://dxbhsrqyrr690.cloudfront.net/sidearm.nextgen.sites/uwf.sidearmsports.com/images/responsive_2025/uac-logo.png) | `FCS_UAC` | `#06205C` | `#EA0A2A` |

## D2 (16)

| Logo | Conference | Key | Primary | Secondary |
| :--: | --- | --- | --- | --- |
| ![CIAA](D2_CIAA.png) | [Central Intercollegiate Athletic Association](https://theciaa.com/images/logos/site/site.png) | `D2_CIAA` | `#0055A5` | `#FFFFFF` |
| ![MEC](D2_MEC.png) | [Mountain East Conference](https://mountaineast.org/images/logos/site/site.png) | `D2_MEC` | `#004B8D` | `#0F6CB6` |
| ![NE10](D2_NE10.png) | [Northeast-10 Conference](https://northeast10.org/images/logos/site/site.png) | `D2_NE10` | `#1F3D7C` | `#D2202F` |
| ![PSAC](D2_PSAC.png) | [Pennsylvania State Athletic Conference](https://psacsports.org/images/logos/site/site.png) | `D2_PSAC` | `#013CA6` | `#A2A9AE` |
| ![CAR](D2_CAR.png) | [Conference Carolinas](https://conferencecarolinas.com/images/2020/9/9/CC_MONOGRAM_FC.png) | `D2_CAR` | `#0A1055` | `#FFB20A` |
| ![SAC](D2_SAC.png) | [South Atlantic Conference](https://thesac.com/images/logos/site/site.png) | `D2_SAC` | `#000000` | `#FDDA1C` |
| ![SIAC](D2_SIAC.png) | [Southern Intercollegiate Athletic Conference](https://thesiac.com/images/logos/site/site.png) | `D2_SIAC` | `#0A233F` | `#68B0E1` |
| ![GSC](D2_GSC.png) | [Gulf South Conference](https://gscsports.org/images/logos/site/site.png) | `D2_GSC` | `#000000` | `#FFBC00` |
| ![GLIAC](D2_GLIAC.png) | [Great Lakes Intercollegiate Athletic Conference](https://gliac.org/images/logos/GLIAC.png) | `D2_GLIAC` | `#013469` | `#5090CD` |
| ![GLVC](D2_GLVC.png) | [Great Lakes Valley Conference](https://glvcsports.com/images/logos/site/site.png) | `D2_GLVC` | `#005696` | `#27661C` |
| ![GMAC](D2_GMAC.png) | [Great Midwest Athletic Conference](https://greatmidwestsports.com/images/logos/site/site.png) | `D2_GMAC` | `#005288` | `#000000` |
| ![NSIC](D2_NSIC.png) | [Northern Sun Intercollegiate Conference](https://northernsun.org/images/logos/site/site.png) | `D2_NSIC` | `#001561` | `#F7DD52` |
| ![GAC](D2_GAC.png) | [Great American Conference](https://greatamericanconference.com/images/logos/site/site.png) | `D2_GAC` | `#002A5C` | `#B5121B` |
| ![LSC](D2_LSC.png) | [Lone Star Conference](https://lonestarconference.org/images/logos/site/site.png) | `D2_LSC` | `#16216A` | `#E31D1A` |
| ![MIAA](D2_MIAA.png) | [Mid-America Intercollegiate Athletics Association](https://themiaa.com/images/logos/site/site.png) | `D2_MIAA` | `#003E7E` | `#D11241` |
| ![RMAC](D2_RMAC.png) | [Rocky Mountain Athletic Conference](https://rmacsports.org/images/logos/site/site.png) | `D2_RMAC` | `#192857` | `#FFC52F` |

## D3 (29)

| Logo | Conference | Key | Primary | Secondary |
| :--: | --- | --- | --- | --- |
| ![ARC](D3_ARC.png) | [American Rivers Conference](https://rollrivers.com/images/logos/site/site.png) | `D3_ARC` | `#006CAF` | `#005C39` |
| ![ASC](D3_ASC.png) | [American Southwest Conference](https://ascsports.org/images/logos/site/site.png) | `D3_ASC` | `#004990` | `#FB0B3F` |
| ![CC](D3_CC.png) | [Centennial Conference](https://dbukjj6eu5tsf.cloudfront.net/centennial.org/images/responsive_2023/logo_main.svg) | `D3_CC` | `#000000` | `#C4CFDA` |
| ![CCIW](D3_CCIW.png) | [College Conference of Illinois and Wisconsin](https://cciw.org/images/logos/site/site.png) | `D3_CCIW` | `#004A98` | `#020202` |
| ![CNE](D3_CNE.png) | [Conference of New England](https://cnesports.org/images/logos/site/site.png) | `D3_CNE` | `#092041` | `#A62139` |
| ![E8](D3_E8.png) | [Empire 8 Athletic Conference](https://empire8.com/images/logos/site/site.png) | `D3_E8` | `#006BB7` | `#FFD51D` |
| ![HCAC](D3_HCAC.png) | [Heartland Collegiate Athletic Conference](https://heartlandconf.org/images/logos/site/site.png) | `D3_HCAC` | `#002856` | `#007853` |
| ![LAND](D3_LAND.png) | [Landmark Conference](https://dbukjj6eu5tsf.cloudfront.net/landmarkconference.org/images/responsive_2021/main/landmark_on-light.svg) | `D3_LAND` | `#003E7E` | `#8A1F03` |
| ![LL](D3_LL.png) | [Liberty League](https://libertyleagueathletics.com/images/logos/site/site.png) | `D3_LL` | `#25326F` | `#B11F26` |
| ![MASCAC](D3_MASCAC.png) | [Massachusetts State Collegiate Athletic Conference](https://sdv.nyc3.cdn.digitaloceanspaces.com/assets/public/sha256/dc/dc0f7be7746779c2578d500ed9304f29cc7f54ac5d5660810b4f1ed81ab39443.png) | `D3_MASCAC` | `#003777` | `#DA0120` |
| ![MIAA](D3_MIAA.png) | [Michigan Intercollegiate Athletic Association](https://miaa.org/images/logos/site/site.png) | `D3_MIAA` | `#00494A` | `#87754B` |
| ![MAC](D3_MAC.png) | [Middle Atlantic Conference](https://gomacsports.com/images/logos/site/site.png) | `D3_MAC` | `#263746` | `#A89F87` |
| ![MWC](D3_MWC.png) | [Midwest Conference](https://midwestconference.org/images/logos/site/site.png) | `D3_MWC` | `#231F20` | `#BA8400` |
| ![MIAC](D3_MIAC.png) | [Minnesota Intercollegiate Athletic Conference](https://miacathletics.com/images/logos/site/site.png) | `D3_MIAC` | `#0076BE` | `#085B44` |
| ![NACC](D3_NACC.png) | [Northern Athletics Collegiate Conference](https://dbukjj6eu5tsf.cloudfront.net/naccsports.org/images/responsive_2022/logo_main.svg) | `D3_NACC` | `#B2A77E` | `#000000` |
| ![NCAC](D3_NCAC.png) | [North Coast Athletic Conference](https://northcoast.org/images/logos/site/site.png) | `D3_NCAC` | `#0054C9` | `#FF151F` |
| ![NESCAC](D3_NESCAC.png) | [New England Small College Athletic Conference](https://nescac.com/images/logos/site/site.png) | `D3_NESCAC` | `#006F53` | `#FFFFFF` |
| ![NEWMAC](D3_NEWMAC.png) | [New England Women's and Men's Athletic Conference](https://newmacsports.com/images/logos/site/site.png) | `D3_NEWMAC` | `#002D58` | `#FFFFFF` |
| ![NJAC](D3_NJAC.png) | [New Jersey Athletic Conference](https://njacsports.com/images/logos/site/site.png) | `D3_NJAC` | `#0E436B` | `#AB9B56` |
| ![NWC](D3_NWC.png) | [Northwest Conference](https://nwcsports.com/images/logos/site/site.png) | `D3_NWC` | `#153E35` | `#9E8959` |
| ![OAC](D3_OAC.png) | [Ohio Athletic Conference](https://upload.wikimedia.org/wikipedia/commons/2/28/Ohio_athletic_conf_logo.png) | `D3_OAC` | `#010101` | `#FDDA24` |
| ![ODAC](D3_ODAC.png) | [Old Dominion Athletic Conference](https://odaconline.com/images/logos/site/site.png) | `D3_ODAC` | `#005AAB` | `#EC151E` |
| ![PAC](D3_PAC.png) | [Presidents' Athletic Conference](https://pacathletics.org/images/logos/site/site.png) | `D3_PAC` | `#2E3144` | `#E2D495` |
| ![SAA](D3_SAA.png) | [Southern Athletic Association](https://dbukjj6eu5tsf.cloudfront.net/saa-sports.com/images/responsive_2024/logo_main.svg) | `D3_SAA` | `#1226AA` | `#323E48` |
| ![SCAC](D3_SCAC.png) | [Southern Collegiate Athletic Conference](https://upload.wikimedia.org/wikipedia/commons/3/35/SCAC_Icon_WhiteBg_%281%29.png) | `D3_SCAC` | `#0F2B63` | `#EBA511` |
| ![SCIAC](D3_SCIAC.png) | [Southern California Intercollegiate Athletic Conference](https://dbukjj6eu5tsf.cloudfront.net/thesciac.org/images/responsive_2023/logo_main.svg) | `D3_SCIAC` | `#65B2E8` | `#231F20` |
| ![UMAC](D3_UMAC.png) | [Upper Midwest Athletic Conference](https://umacathletics.com/images/logos/site/site.png) | `D3_UMAC` | `#000000` | `#6DD1E7` |
| ![USAS](D3_USAS.png) | [USA South Athletic Conference](https://usasouth.net/images/logos/USA-South.png) | `D3_USAS` | `#081F40` | `#C5203E` |
| ![WIAC](D3_WIAC.png) | [Wisconsin Intercollegiate Athletic Conference](https://wiacsports.com/images/logos/site/site.png) | `D3_WIAC` | `#0055A5` | `#ED1B2F` |

## Historical (4)

| Logo | Conference | Key | Primary | Secondary |
| :--: | --- | --- | --- | --- |
| ![BSOV](FCS_BSOV.png) | [Big South-OVC Football Association](https://ovcsports.com/images/2023/6/7/Big_South_OVC_Logo.jpg) | `FCS_BSOV` | `#A61743` | `#0082BE` |
| ![ASUN](FCS_ASUN.png) | [ASUN Conference](https://asunsports.org/images/logos/site/site.png) | `FCS_ASUN` | `#4C4F54` | `#F4E501` |
| ![BSOU](FCS_BSOU.png) | [Big South Conference](https://bigsouthsports.com/images/logos/site/site.png) | `FCS_BSOU` | `#0083C0` | `#F07622` |
| ![WAC](FCS_WAC.png) | [Western Athletic Conference](https://raw.githubusercontent.com/therookietruther/RTOLogosD2D3NAIA/main/logos/conference/light/WAC.png) | `FCS_WAC` | `#99002A` | `#DAD5CD` |
