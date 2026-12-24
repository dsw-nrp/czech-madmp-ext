# České rozšíření strojově zpracovatelných plánů správy dat (maDMP)

*Stručný souhrn výstupu. Úplná dokumentace je v angličtině, viz [README](../README.md).*

## Co to je

Rozšíření mezinárodního standardu [RDA DMP Common Standard](https://github.com/RDA-DMP-Common/RDA-DMP-Common-Standard)
(DCS) verze 1.3 o údaje potřebné v českém prostředí a v Národní repozitářové platformě (NRP). Plán správy dat vytvořený
v nástroji pro plánování správy dat se díky němu dá předat jiným systémům (repozitářům, národnímu metadatovému adresáři,
poskytovatelům podpory, informačním systémům o výzkumu), aniž by ho někdo musel přepisovat.

Rozšíření navazuje na aplikační profil evropského projektu [OSTrails](https://docs.ostrails.eu/en/latest/commons/dmp/application-profile.html)
a na český metadatový model [CCMM 2.0](https://github.com/techlib/CCMM).

## Co obsahuje

| Část | Kde |
| --- | --- |
| Specifikace 14 českých polí a převzatých 15 polí OSTrails | [reference.md](reference.md) |
| JSON schéma, přísnější schéma „ready“ a kontext JSON-LD | [schema/](../schema) |
| Šablona dokumentu pro Data Stewardship Wizard, která plán vyexportuje | [src/](../src) |
| Mapování ze znalostního modelu NRP | [mapping-km.md](mapping-km.md) |
| Mapování na CCMM 2.0 | [mapping-ccmm.md](mapping-ccmm.md) |
| Návrh úprav znalostního modelu | [km-proposal.md](km-proposal.md) |
| Příklady a automatické testy | [examples/](../examples), [tests/](../tests) |

## Co je v rozšíření specificky české

* **Projekty a výsledky:** kódy projektů (CEP) a výsledků (RIV) z IS VaVaI, program a veřejná soutěž, IČO organizací bez
  identifikátoru ROR.
* **Obory:** klasifikace FORD s kódem a identifikátorem, jak ji vyžaduje CCMM.
* **Repozitáře NRP:** cílový repozitář datové sady, identifikátor záznamu a stav uložení (plánováno, koncept, zveřejněno).
* **Osobní a citlivá data:** právní základ podle GDPR, zvláštní kategorie údajů, správci a zpracovatelé, posouzení vlivu
  (DPIA), vyjádření etické komise a jeho číslo, omezení místa uložení.
* **Předvyplnění metadat:** plán obsahuje údaje, ze kterých lze připravit koncept záznamu podle CCMM 2.0.

## Vlastnosti

* Každý dokument zůstává platným dokumentem DCS 1.3. Nástroje, které rozšíření neznají, ho přečtou a nová pole přeskočí.
* Všechna přidaná pole jsou nepovinná, takže plán lze exportovat kdykoli během projektu.
* Přísnější schéma „ready“ ukáže, co v plánu ještě chybí pro předání repozitáři.

## Vazba na projekt

Rozšíření vzniklo v klíčové aktivitě 5.2 projektu Národní repozitářová platforma pro výzkumná data a pokrývá její část
týkající se strojově zpracovatelných plánů správy dat. Vizualizaci plánování správy dat tento repozitář neobsahuje.

## Stav a omezení

Verze 1.0.0. Současný znalostní model (1.0.2) neumí naplnit všechna pole: chybí v něm zejména repozitář a záznam datové
sady, program a veřejná soutěž. Tato pole jsou definována a otázky pro ně navrhuje [km-proposal.md](km-proposal.md).
