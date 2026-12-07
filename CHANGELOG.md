# Changelog

## [1.1.8] – 2026-12-07
### 🌡️ Frittstående temperaturfølere (GSM Remote 12–24 M1)

- Ny temperatursensor for valgte enheter i sensorgruppen som rapporterer numerisk `temperature` i AppView v4, blant annet de to temperaturprobene på **GSM Remote 12–24 M1**.
- 0 °C regnes som gyldig måling. Manglende eller ugyldige verdier (f.eks. `X`) oppretter ingen sensor ved oppsett.
- Enheter som også har AMS-målinger beholder modellnavnet `Energy Meter`.
- Eksisterende termostat-, relé- og AMS-håndtering og entitets-ID-er er uendret.
- Testet på fysisk GSM Remote 12–24 M1 av bidragsyter, og regresjonstestet på HA Test (SI-3, SI-4, AMS, releer).
- Takk til @jkirkebo for bidraget (#7).

---

## [1.1.8] – 2026-12-07
### 🌡️ Standalone temperature probes (GSM Remote 12–24 M1)

- New temperature sensor for selected devices in the sensor group reporting numeric AppView v4 `temperature`, including the two temperature probes on **GSM Remote 12–24 M1**.
- 0 °C is a valid reading. Missing or invalid values (e.g. `X`) do not create a sensor during setup.
- Devices that also have AMS metrics keep the `Energy Meter` model name.
- Existing thermostat, relay and AMS handling and entity unique IDs are unchanged.
- Tested on a physical GSM Remote 12–24 M1 by the contributor, and regression-tested on HA Test (SI-3, SI-4, AMS, relays).
- Thanks to @jkirkebo for the contribution (#7).

---

## [1.1.7] – 2026-11-18
### 🔌 Valgfri relédiagnostikk og Home Assistant-kompatibilitet

- To nye diagnostikkentiteter for termostater, **deaktivert som standard**: **Reléstatus** (`switch_state.Value`) og **Siste rapporterte reléendring** (`switch_state.Created`).
- Leser Sikoms `Device/All` bare når minst én av disse entitetene er aktivert, og høyst én gang hvert femte minutt. Begge deler samme API-oppslag.
- Relédata er sist rapporterte verdier fra Sikom. Forsinkelse og korte sykluser mellom avlesninger kan gi ufullstendig driftstidshistorikk. `hvac_action` er fortsatt temperaturbasert.
- Erstatter de utgåtte climate-egenskapene `_attr_temperature_unit`, `current_temperature` og `target_temperature` med deres `native_`-alternativer for kompatibilitet med kommende Home Assistant-versjoner.
- Testet på HA Test med SI-3 og SI-4. Begge diagnostikkentiteter er testet separat, og femminuttersbegrensningen er bekreftet i logg.

---

## [1.1.7] – 2026-11-18
### 🔌 Optional relay diagnostics and Home Assistant compatibility

- Adds two thermostat diagnostic entities, **disabled by default**: **Relay status** (`switch_state.Value`) and **Last reported relay change** (`switch_state.Created`).
- Requests Sikom `Device/All` only while at least one diagnostic entity is enabled, at most once every five minutes. Both share the same request.
- Relay values are Sikom-reported, potentially delayed, and short cycles between polls may be missed. `hvac_action` remains temperature-based.
- Replaces deprecated climate properties `_attr_temperature_unit`, `current_temperature`, and `target_temperature` with their `native_` counterparts for future Home Assistant compatibility.
- Tested on HA Test with SI-3 and SI-4. Both diagnostic entities were tested independently, and the five-minute limit was confirmed in logs.

---

All notable changes to this project will be documented here.

## [1.1.6] – 2026-09-19  
### 🛠️ Home Assistant Device Registry-kompatibilitet

Denne versjonen oppdaterer Sikom-integrasjonen for nyere endringer i Home Assistant sitt Device Registry API.

### Endringer

- **Oppdatert Device Registry-håndtering**
  - Erstatter utdaterte mapping-kall mot `device_registry.devices` med støttede API-er.
  - Oppdaterer håndtering av tilknytning mellom devices og config entries.

- **Mer robust registry-opprydding**
  - Identifier-håndteringen tåler nå registry-data med flere verdier uten å feile med `too many values to unpack`.
  - Fjerner den misvisende hardkodede loggtaggen `v1.1.3-registry-cleanup`.

- **Ingen funksjonelle endringer i Sikom-styringen**
  - Ingen endringer i `unique_id`, entiteter eller konfigurasjon.
  - Ingen reinstallasjon er nødvendig.

### Status

- Testet på Home Assistant **2026.9.3**.
- Testet med flere restarter og lengre drift uten nye Sikom-feil i loggen.
- Verifisert kommunikasjon begge veier: **Home Assistant → Sikom** og **Sikom/app → Home Assistant**.

---

## [1.1.6] – 2026-09-19  
### 🛠️ Home Assistant Device Registry compatibility

This release updates the Sikom integration for recent Home Assistant Device Registry API changes.

### Changes

- **Updated Device Registry handling**
  - Replaces deprecated mapping access to `device_registry.devices` with supported APIs.
  - Updates handling of device-to-config-entry relationships.

- **More robust registry cleanup**
  - Identifier handling now tolerates registry data containing additional values without failing with `too many values to unpack`.
  - Removes the misleading hard-coded `v1.1.3-registry-cleanup` log tag.

- **No functional changes to Sikom control**
  - No changes to `unique_id`, entities, or configuration.
  - No reinstallation is required.

### Status

- Tested on Home Assistant **2026.9.3**.
- Tested across multiple restarts and extended runtime without new Sikom errors in the log.
- Bidirectional communication verified: **Home Assistant → Sikom** and **Sikom/app → Home Assistant**.

---

## [1.1.5] – 2026-01-24  
### 🧹 Forbedret navngivning av entiteter (entity naming cleanup)

Denne versjonen rydder opp i hvordan **device-navn og entitetsnavn kombineres** i Home Assistant, og forhindrer at samme navn blir gjentatt flere ganger i nye entiteter.

Endringen er gjort i tråd med Home Assistant sine anbefalte retningslinjer for `has_entity_name`.

### Endringer

- **Korrigert navngivning av temperatursensorer**
  - *Målt temperatur* og *temperaturprobe* bruker nå kun entitetsnavn, og lar Home Assistant kombinere dette korrekt med device-navn.
  - Forhindrer nye entiteter med doble navn som f.eks.  
    `panelovner_hytte_panelovner_hytte_temperaturprobe`.

- **Ryddigere visning av gateway-entiteter**
  - Gateway-tilkobling vises nå som **«Tilkobling»** under *Sikom Gateway*.
  - Gir mer konsistent og forutsigbar presentasjon i UI.

- **Ingen endringer i `unique_id` eller historikk**
  - Eksisterende entiteter og historikk påvirkes ikke ved vanlig oppgradering.
  - Ingen automasjoner eller dashboards brytes.

### Viktig informasjon

- Home Assistant endrer **ikke eksisterende `entity_id` automatisk**.
  - Installasjoner som er oppgradert over tid kan derfor fortsatt ha eldre `entity_id` med doble navn.
  - Dette er en begrensning i Home Assistant sin entity registry og kan ikke løses automatisk uten å bryte historikk.

- For helt nye installasjoner (eller nye entiteter som opprettes etter oppgradering) vil navngivningen nå være korrekt og ryddig.

### Status

- Testet på:
  - Eksisterende installasjoner med historikk
  - Ren test-installasjon (ny config entry)
- Anbefalt som **stabil utgivelse**.

---

## [1.1.5] – 2026-01-24  
### 🧹 Entity naming cleanup

This release improves how **device names and entity names are combined** in Home Assistant, preventing duplicated base names in newly created entities.

The changes follow Home Assistant’s recommended usage of `has_entity_name`.

### Changes

- **Corrected naming for temperature sensors**
  - *Measured temperature* and *relay temperature probe* sensors now rely solely on the entity name, allowing Home Assistant to combine it correctly with the device name.
  - Prevents new entities with duplicated names such as  
    `panelovner_hytte_panelovner_hytte_temperaturprobe`.

- **Cleaner gateway entity presentation**
  - Gateway connectivity is now shown as **“Tilkobling”** under *Sikom Gateway*.
  - Provides a more consistent and predictable UI.

- **No changes to `unique_id` or history**
  - Existing entities and history are not affected by normal upgrades.
  - No automations or dashboards are broken.

### Important information

- Home Assistant does **not automatically rename existing `entity_id`s**.
  - Installations upgraded over time may therefore retain older entity IDs with duplicated names.
  - This is expected Home Assistant behavior and cannot be changed automatically without breaking history.

- New installations (or newly created entities after upgrading) will now use clean and correct naming.

### Status

- Tested on:
  - Existing installations with historical data
  - Clean test installations (new config entry)
- Recommended as a **stable release**.


## [1.1.4] – 2026-01-21
### 🌡️ Forbedret støtte for temperaturprober (Eco Controller 3 4G) + stabilisering

Denne versjonen reintroduserer og verifiserer støtte for **kablede temperaturprober på Eco Controller 3 4G** i den nye AppView-baserte arkitekturen (v1.1.x).

Endringene er basert på faktiske AppView-data og testing fra brukere med tilkoblede prober.

### Endringer

- **Temperaturprober på relé-utganger**
  - Temperatursensor opprettes automatisk når et relé rapporterer numerisk `temperature`-verdi.
  - Reléer uten probe (eller uten numerisk verdi) ignoreres korrekt.
  - Ingen “tomme” eller tekstbaserte temperatursensorer opprettes.

- **Bevart og gjenopprettet alarm-tekst**
  - Alarmmelding på alarminngang vises nå korrekt igjen.
  - Filtrering av tekstverdier påvirker ikke alarm-relaterte sensorer.

- **Mer presis filtrering av AppView-data**
  - Kun felter som faktisk eksisterer i AppView-responsen eksponeres som entiteter.
  - Reduserer støy, *unavailable* og misvisende sensorer.

- **Forutsigbar oppførsel ved reinstallasjon**
  - Ved sletting og ny installasjon opprettes kun aktive og gyldige enheter.
  - Eldre/legacy-entiteter fra tidligere versjoner blir ikke med videre.

### Viktig informasjon

- Denne versjonen endrer **ikke** historikk eller `unique_id` ved vanlig oppgradering.
- Full reinstallasjon vil, som alltid i Home Assistant, gi nytt og ryddig entitetsoppsett,
  men uten historikk fra tidligere entiteter.

### Status

- Testet mot:
  - Eco Controller 3 4G **med** temperaturprobe
  - Eco Controller 3 4G **uten** temperaturprobe
- Anbefales først som **pre-release** før endelig stabil utgivelse.

---

## [1.1.4] – 2026-01-21
### 🌡️ Improved temperature probe support (Eco Controller 3 4G) + stabilization

This release reintroduces and validates support for **wired temperature probes on Eco Controller 3 4G**
within the new AppView-based architecture introduced in v1.1.x.

Changes are based on real AppView responses and user testing with connected probes.

### Changes

- **Temperature probes on relay outputs**
  - Temperature sensors are created automatically when a relay reports a numeric `temperature` value.
  - Relays without probes (or without numeric values) are correctly ignored.
  - No empty or text-based temperature entities are created.

- **Restored alarm message handling**
  - Alarm text from the alarm input is now correctly exposed again.
  - Text filtering does not affect alarm-related sensors.

- **More accurate AppView data filtering**
  - Only fields actually present in the AppView response are exposed as entities.
  - Reduces noise, unavailable, and misleading sensors.

- **Predictable behavior on reinstallation**
  - Removing and re-adding the integration creates only valid, active entities.
  - Legacy entities from older versions are not carried forward.

### Important information

- This release does **not** affect history or `unique_id` during normal upgrades.
- As with all Home Assistant integrations, a full reinstall results in a clean setup
  without historical data from previous entities.

### Status

- Tested with:
  - Eco Controller 3 4G **with** temperature probe
  - Eco Controller 3 4G **without** temperature probe
- Recommended as a **pre-release** before final stable release.

---

## [1.1.2] – 2026-01-08  
### 🧹 Stabilisering og opprydding etter større interne endringer

Denne versjonen fullfører arbeidet som startet i **v1.1.0–v1.1.1**, med fokus på stabilitet, forutsigbar oppgradering og ryddigere håndtering av enheter og entiteter i Home Assistant.

### Endringer

- **Stabil og konsistent bruk av `unique_id`**
  - Sikrer at entiteter gjenkjennes korrekt ved oppgradering og reinstallasjon.
  - Hindrer at nye duplikater opprettes ved senere oppgraderinger.

- **Forbedret håndtering av eldre installasjoner**
  - Bedre samspill mellom eksisterende config entries og ny intern struktur.
  - Mer robust oppstart etter oppgradering fra både `v1.0.x` og `v1.1.1`.

- **Oppdatert blueprint**
  - Tilpasset ny entitetsstruktur og forbedret varsling.

### Viktig informasjon

Ved oppgradering fra eldre versjoner kan **inaktive eller gamle enheter bli liggende igjen** i Home Assistant.
Dette er forventet oppførsel, da Home Assistant ikke sletter enheter automatisk når intern struktur endres.

For et helt ryddig oppsett anbefales det å **slette og legge til integrasjonen på nytt én gang**.
Dette vil normalt **ikke påvirke automasjoner, scripts eller dashboards**, da integrasjonen benytter stabile `unique_id`.

### Anbefaling

Denne versjonen anbefales for alle brukere som har oppgradert fra tidligere **1.0.x** eller **1.1.x**-versjoner.

---

## [1.1.2] – 2026-01-08  
### 🧹 Stabilization and cleanup after major internal changes

This release completes the work introduced in **v1.1.0–v1.1.1**, focusing on stability, predictable upgrades, and cleaner handling of devices and entities in Home Assistant.

### Changes

- **Stable and consistent `unique_id` usage**
  - Ensures entities are correctly recognized during upgrades and reinstalls.
  - Prevents new duplicate entities from being created in future upgrades.

- **Improved handling of existing installations**
  - Better interaction between existing config entries and the new internal structure.
  - More robust startup after upgrading from both `v1.0.x` and `v1.1.1`.

- **Updated blueprint**
  - Adapted to the new entity structure and improved notifications.

### Important information

When upgrading from older versions, **inactive or legacy devices may remain** in Home Assistant.
This is expected behavior, as Home Assistant does not automatically remove devices when an integration’s internal structure changes.

For a fully clean setup, it is recommended to **remove and re-add the integration once**.
This will normally **not affect automations, scripts, or dashboards**, as the integration uses stable `unique_id`s.

### Recommendation

This release is recommended for all users upgrading from earlier **1.0.x** or **1.1.x** versions.

---

## [1.1.1] – 2026-01-05  
### 🛠️ Fikset – Migrering for eksisterende installasjoner

Denne versjonen retter et migreringsproblem som kunne oppstå ved oppgradering fra eldre versjoner til **v1.1.0**, hvor Home Assistant kunne vise *Migration Error* og midlertidig fjerne alle entiteter.

### Endringer

- **Automatisk migrering av eksisterende config entries**
  - `async_migrate_entry` er nå implementert.
  - Rydder opp i utgåtte konfigurasjonsfelt (bl.a. `ADRESSE`).
  - Oppdaterer intern config-versjon på en trygg måte.

- **Oppdatert config entry-versjon**
  - Sikrer at Home Assistant korrekt trigget migrering ved oppgradering.

### Viktig
- **Ingen reinstallering er nødvendig** fra og med denne versjonen.
- Brukere som allerede har slettet og lagt inn integrasjonen på nytt påvirkes ikke negativt.

### Anbefaling
Alle brukere på **v1.1.0** anbefales å oppgradere til **v1.1.1** for å sikre korrekt migrering og stabil oppstart.

---

### 🛠️ Fixed – Migration for existing installations

This release fixes a migration issue that could occur when upgrading from older versions to **v1.1.0**, where Home Assistant could report a *Migration Error* and temporarily remove all entities.

### Changes

- **Automatic migration of existing config entries**
  - `async_migrate_entry` is now implemented.
  - Cleans up deprecated configuration fields (including `ADRESSE`).
  - Safely updates the internal config entry version.

- **Updated config entry version**
  - Ensures Home Assistant correctly triggers migration during upgrades.

### Important
- **No reinstallation is required** starting from this version.
- Users who have already removed and re-added the integration are not negatively affected.

### Recommendation
All users on **v1.1.0** are recommended to upgrade to **v1.1.1** to ensure proper migration and stable startup.

---

## [1.1.0] – 2026-01-04  
### 🧠 Forbedret oppsett, stabilitet og datagrunnlag (AppView)

Denne versjonen markerer en større intern forbedring av integrasjonen, med fokus på stabilitet, ryddigere oppstart og mer presis håndtering av data fra Sikom sitt *AppView*-endepunkt.

Endringene er bakoverkompatible for de fleste brukere, men konfigurasjonsflyten og intern datamodell er forbedret sammenlignet med **1.0.x**.

### Viktige forbedringer

- **Ny og mer robust config flow:**
  - Gateway (sentralenhet) identifiseres eksplisitt.
  - Brukeren velger hvilke enheter som skal inkluderes.

- **Forbedret håndtering av AppView v4.0:**
  - Kun tilgjengelige og gyldige måleverdier opprettes som sensorer.
  - Fjerner støy fra sensorer som tidligere ble stående som *utilgjengelig*.

- **Mer presis filtrering av temperaturverdier:**
  - Temperatursensorer opprettes kun når gyldig temperatur faktisk rapporteres.

- **Ny AppView Heartbeat (diagnostisk sensor):**
  - Bekrefter at integrasjonen mottar oppdateringer fra Sikom-skyen.
  - Oppdateres automatisk ca. hvert **5.–6. minutt**.

- Forbedret intern struktur og koordinering av API-data.

### Merk
Denne versjonen bygger videre på dagens offentlige **Connome / AppView API**.  
Integrasjonen er gjort mer robust mot endringer i tilgjengelige felter, men fremtidige endringer i Sikom sin backend kan fortsatt påvirke funksjonalitet.

### Anbefaling
Alle brukere anbefales å oppgradere til **v1.1.0** for best stabilitet og ryddigere entitetsoppsett.

---

### 🧠 Improved setup, stability, and AppView handling

This release introduces significant internal improvements focused on stability, clean startup behavior, and more accurate handling of data from Sikom’s *AppView* endpoint.

While largely backward compatible, configuration flow and internal data handling have been improved compared to the **1.0.x** series.

### Key improvements

- **New and more robust configuration flow:**
  - Explicit gateway (controller) identification.
  - User-controlled device selection.

- **Improved handling of AppView v4.0:**
  - Sensors are only created for values that are actually available.
  - Eliminates noisy *unavailable* entities.

- **More accurate temperature handling:**
  - Temperature sensors are created only when valid values are reported.

- **New AppView Heartbeat diagnostic sensor:**
  - Confirms ongoing communication with the Sikom cloud.
  - Updates automatically every **~5–6 minutes**.

- Improved internal structure and API coordination.

### Note
This version continues to rely on the current public **Connome / AppView API**.  
While more resilient to API changes, future backend updates by Sikom may still affect functionality.

### Recommendation
All users are recommended to upgrade to **v1.1.0** for improved stability and cleaner entity management.

---

## [1.0.8] – 2025-12-31  
### 🔐 Hotfix – Sikom API klientvalidering  

Denne versjonen retter en feil i **v1.0.7** der enkelte API-kall kunne feile med  
`403 Forbidden` etter nye klientkrav hos **Sikom / Connome BPAPI**.

**Endringer:**  
- API-kall etterligner nå en standard nettleser (User-Agent og HTTP-headere).  
- Løser `403 Forbidden` på:
  - `VerifyCredentials`
  - `AddProperty`
  - `TurnOn` / `TurnOff`
- Forbedret stabilitet ved styring og statusoppdateringer.  
- Ingen endringer i konfigurasjon, entiteter eller brukerinndata.

**Anbefaling:**  
Alle brukere anbefales å oppdatere til **v1.0.8** dersom de opplever  
`Authentication failed (403)` eller ustabil styring.

---

### 🔐 Hotfix – Sikom API client validation  

This release fixes an issue in **v1.0.7** where certain API calls could fail with  
`403 Forbidden` due to new client validation requirements in the  
**Sikom / Connome BPAPI**.

**Changes:**  
- API requests now mimic a standard browser client (User-Agent and headers).  
- Fixes `403 Forbidden` errors on:
  - `VerifyCredentials`
  - `AddProperty`
  - `TurnOn` / `TurnOff`
- Improved stability for control actions and status updates.  
- No changes to configuration, entities, or user input.

**Recommendation:**  
All users are recommended to update to **v1.0.8** if they experience  
`Authentication failed (403)` or unreliable control.

---

## [1.0.7] – 2025-12-30  
### 🔐 Fikset – Autentisering og stabilitet mot Sikom API  

Denne versjonen gjenoppretter stabil tilkobling mot **Sikom / Connome BPAPI** etter endringer på serversiden som kunne føre til `401/403 Authentication failed`.

**Endringer:**  
- Normaliserer passord-input (fjerner skjulte tegn ved copy/paste).  
- Automatisk håndtering av konti som krever `!!!`-suffix på passord.  
- Autentisering verifiseres eksplisitt via `VerifyCredentials`.  
- Forbedret feilhåndtering og logging ved innlogging.

**Anbefaling:**  
Oppdater til **v1.0.7** dersom integrasjonen sluttet å fungere uten lokale endringer.  
Ingen endringer i konfigurasjon eller entiteter er nødvendig.

---

### 🔐 Fixed – Authentication and API stability  

This release restores reliable connectivity to the **Sikom / Connome BPAPI** after server-side changes that caused `401/403 Authentication failed` errors.

**Changes:**  
- Normalizes password input (removes hidden copy/paste characters).  
- Automatically handles accounts requiring a `!!!` password suffix.  
- Explicit authentication verification via `VerifyCredentials`.  
- Improved error handling and login logging.

**Recommendation:**  
Update to **v1.0.7** if the integration stopped working without local changes.  
No configuration or entity changes are required.

---

## [1.0.6] – 2025-10-28  
### 🌡️ Ny funksjon – Temperaturprober og automatisk API-oppdatering  

Denne versjonen utvider støtten for **GSM Eco Controller 3 (4G)** med automatisk oppdagelse av kablede temperaturfølere tilknyttet relé 1 og 2.  
I tillegg oppdateres nå alle data automatisk hvert **5.–6. minutt** via *AppView*-endepunktet.

**Endringer:**  
- Automatisk opprettelse av temperatursensorer for relé 1 og 2.  
- Støtte for flere prober – én sensor per relé med gyldig temperatur.  
- Automatisk *AppView v4.0*-refresh hvert 5.–6. minutt.  
- Forbedret intern logging.

**Anbefaling:**  
Oppdater til **v1.0.6** dersom du bruker **Eco Controller 3 (4G)**.

---

### 🌡️ Added – Temperature probes and automatic API refresh  

Extends support for **GSM Eco Controller 3 (4G)** by automatically detecting wired temperature probes on relay 1 and 2.  
Introduces a scheduled *AppView* refresh every **5–6 minutes**.

**Changes:**  
- Automatic creation of temperature sensors for relays 1 and 2.  
- One sensor per relay with valid temperature.  
- Automatic *AppView v4.0* refresh every 5–6 minutes.  
- Improved internal logging.

---

## [1.0.5] – 2025-10-25  
### 🔧 Hotfix – Tilbakestilling til v1.0.3  

Denne versjonen ruller hele kodebasen tilbake til siste stabile versjon.

**Endringer:**  
- Tilbakestilt til v1.0.3.  
- Fjernet regresjoner introdusert i v1.0.4.

---

### 🔧 Hotfix – Rollback to v1.0.3  

This release restores the last stable codebase.

**Changes:**  
- Full rollback to v1.0.3.  
- Removed regressions from v1.0.4.

---

## [1.0.4] – 2025-10-24  
### 🔥 Ny funksjon – Grunnleggende temperatursensor  

Første versjon av temperatursensor for **Eco Controller 3 (GEC-III)**.

---

### 🔥 Added – Basic temperature sensor  

Initial temperature sensor support for **Eco Controller 3 (GEC-III)**.

---

## [1.0.3] – 2025-09-23  
### 🧩 Rettet  
- Fjernet duplikate “tomskall”-enheter.  
- Termostat og temperatursensor grupperes nå korrekt.

---

### 🧩 Fixed  
- Removed duplicate “empty shell” devices.  
- Thermostat and temperature sensor are now grouped correctly.

---

## [1.0.2] – 2025-09-22  
### ➕ Nytt  
- Ny `*_målt_temperatur`-sensor.  
- Støtte for **Eco Glamox Receiver**.

---

### ➕ Added  
- New `*_measured_temperature` sensor.  
- Support for **Eco Glamox Receiver**.

---

## [1.0.1] – 2025-09-20  
### ✏️ Endret  
- Oppdatert README med engelsk installasjonsguide.

---

### ✏️ Changed  
- Updated README with English installation guide.

---

## [1.0.0] – 2025-09-15  
### 🚀 Første offisielle utgivelse  

---

### 🚀 Initial release  
