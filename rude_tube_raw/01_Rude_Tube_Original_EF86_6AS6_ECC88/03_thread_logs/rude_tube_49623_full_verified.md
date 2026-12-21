# GroupDIY Thread 49623 — Full Verified Errata, Quotes & Build Log (Pages 1–9, Posts #1–#245)

* **Thread Title:** The Rude Tube Build / Support Thread (MAJ + PSU)

* **URL:** https://groupdiy.com/threads/the-rude-tube-build-support-thread-maj-psu.49623/

* **Thread Starter:** `drask` (Aug 23, 2012)

* **Total Scope Scraped via Firecrawl Fastmcp:** All 9 pages (`page-1` through `page-9`), Posts `#1` through `#245` (latest post Oct 28, 2026), all returned HTTP `200`.

* **Verification Role:** Primary errata log cross-checked against `Rude Tube Schematic.png`, `Rude Tube PSU.png`, `Main+PSU BOM.pdf` (`30.12.2025`), and `rude_tube_45502_full.md`.

## Quick Master Resolution Table (Critical Bugs, Errata & BOM Conflicts)

| Item / Component | Problem / Ambiguity in Manual & BOM | Verified Resolution (Verbatim Source) | 
| ----- | ----- | ----- | 
| **General Rule** | `drask` manual & BOM numbering differs from schematic and contains errors | Build **strictly to the schematic**, not the manual. (`#8` `bernbrue`, `#218` `bernbrue`) | 
| **PSU `LM350` (Heater Regulator)** | PCB pinout mistake | Swap/inverse **pin 2 and pin 3** of the `LM350`. (`#21` `drask`). Optional upgrade: `LM338` (5A) runs way cooler, same pin swap required (`#198` `kambo`). | 
| **PSU `R1` (`470R`)** | Smoking under no-load / power-up | Do NOT power PSU unloaded — connect at least one mainboard with tubes installed. Transformer AC must be 250–270V max. Upgrade to **`5W 470R`** if still hot. (`#28` `jandoste`, `#29` `bernbrue`) | 
| **Mainboard `R22` (`6k8`)** | `2W` burns hot, chars PCB underneath | Upgrade to **`3W` minimum, `5W` recommended**. (`#209` `kambo`, `#210` `bernbrue`) | 
| **Mainboard `R27` / general resistors** | Power rating ambiguity | Use `1/4W` everywhere except **`R22`, `R27`**, and HT section (`2W`+). For Zener: `1.3W`. (`#19` `drask`, `#20` `bernbrue`) | 
| **PSU `C5` (`0.47uF` / `1uF`)** | `250V` is insufficient unloaded | **Minimum `400V`** (`300–360V` unloaded B+!). `Panasonic ECW-F2W105JA` (`1uF/450V`) cited. (`#5` `drask`, `#60` `drask`, `#62` `drask`, `#200–#201` `bernbrue`) | 
| **PSU `C10` / `C11`** | Over-spec'd voltage in BOM | `C10`: ceramic OK, `450V` not necessary (`#5` `drask`). `C11`: `2200uF 25V` works, `35V` safer (`#7` `drask`). | 
| **Mainboard Film Caps (`C6`, `C8`, `C9` vs `C10–C14`)** | Conflicting early advice (`63V` burned pots!) | **All DC-blocking caps (`C6`, `C8`, `C9`) MUST be `>=250V`**. Cathode/peak caps (`C10–C14`): `63V/65V` is OK. B+ caps: `>=400V`. (`#73` `bernbrue`, `#91` `memestudio`, `#93` `bernbrue`, `#95` `bernbrue`) | 
| **BOM `100uF/6V` vs `10uF/63V`** | Typo in BOM | **`100uF / 6V`** (or higher voltage, preferably Low ESR) is correct. (`#23` `bernbrue`) | 
| **Resistor Values (`32K`, `2K8`, `70K`, `8K25`, `R17`, `R19`)** | Non-standard / missing values | `32K` → `33K` OK; `2K8` → 2 resistors in series; `70K` → `71K` OK; `8K25` → `8K2` OK; `R17 50K` → `51K` OK; **`R19` ≠ `4M7`** (`9.1K` provisional, check schematic!). (`#3`, `#7` `drask`) | 
| **`C1` & `R2` (Input Zobel)** | Whether to populate | **Omit `C1` & `R2`** for 1:1 line-level input transformers. Only needed for 1:7 mic transformers (e.g., Jensen `11P1`: `13k` + `620pF`). (`#25` `bernbrue`, `#150` `Bobby Baird`, `#153` `Bobby Baird`) | 
| **Power Transformer Secondary** | Center-tap confusion | `250V 0.1A / 9V 2.5A / 24V 0.5A` (`#37` `drask`). **Do NOT use middle pin** of the 3-pin 250V connector — use pins 1 & 3 only (`#106` `bernbrue`). EU alt: Don Audio `220V-9V-5V` w/ 5V relays (`#204–#205`). | 
| **Output Pot & Bias Meter** | Missing value / meter purpose | Output pot = **`22K log`** (`#27` `drask`). `1mA` meter shows **6AS6 cathode current** (NOT VU!) and is an **essential part of the bias section** (`#80`, `#181` `bernbrue`). | 
| **Overdrive Switch / Voltage Divider** | `ON-OFF-ON` doesn't work; manual pot wiring wrong | Needs 3-position **`DP3T ON-Z-ON`** toggle or Lorlin (`#123` `bernbrue`, `#142`). Alternatively, remove the `470K+470K+60K` divider and wire the **`1M log` Drive pot** directly (`#190` `bernbrue`, `#191` `kambo`). | 
| **`SWa` Lorlin & `SQUISH`** | Wiring errors causing no sound / squealing | Bridge **pin 2–6 on `SWa`** Lorlin (`#117` `bernbrue`). Bridge `SQUISH` switch contacts (or use 500k pot for variable compression); `C7` (`C9` in schematic) must connect to GND (`#116` `bernbrue`, `#148` `Bobby Baird`). | 
| **`DI` Jack (Shorting)** | Squealing if non-shorting | Use unbalanced **shorting jack**: pad 1=GND/shield, pad 2=sleeve/tx sec, pad 3=tip/EF86; shorts 2–3 when unplugged (`#148` `Bobby Baird`, `#189` `kambo`). | 
| **Audio Transformers (`WSM10K/10K`, `XS1100`, Cinemag)** | Wiring / high output level | Input `WSM10K/10K`: do not connect Pin 6 (`#138` `bernbrue`). Output `XS1100` **`4:1`** step-down: short `2–4`, `1–5`, `8–9`; out on `7` & `10` (`#163` `kambo`). DCR measured: Pri `119Ω` (1–2), `135Ω` (4–5), `240Ω` (1–4); Sec `78.2Ω` (7–8), `70.6Ω` (9–10), `140Ω` (8–9) (`#188` `mrkrawn`). Verified alt: Cinemag `CMLI-15/15B` in / `CM-2810` out (`#240` `Bobby Baird`). | 
| **`C7` LPF Cap** | Original too dark / fizzy | `330pF` polystyrene cuts fizz gently starting \~5 kHz, -6 dB @ \~12 kHz (`#131` `baadc0de`); or remove/switch to taste (`#197` `kambo`). | 
| **`6AS6` Tube Substitute** | Russian `6Ж2П-ЕВ` (`6SH2P-EV`) | Early heater thermal shutdown blamed on wrong `6AS6` (`#66–#69`); `mrkrawn` swapped to Sylvania `6AS6` (`#171`); `Bobby Baird` used Mullard `6AS6` (`#240`). | 

## Page-by-Page Verbatim Log & Key Posts

### Page 1 (Posts #1–#30, Aug–Sep 2012)

* **#1 `drask`:** OP lists MediaFire links (now dead 404), `twin-x.com` (now hijacked), and GroupDIY design thread `45502`.

* **#3 `drask`:**

  * 32K: `"You can use 33K (I use this in my prototype, work perfectly) or use two resistors in serie."`

  * 2K8: `"Serie with two resistor"`

  * 70K: `"you can. I try with 71K and work."`

  * 8K25: `"yes you can use 8K2. There is not big change. I've tried."`

  * `"No, R19 is not 4M7."`

* **#5 `drask`:** PSU `C5`: `"It's not preferable to use 250v. I prefer that you use 400v. Voltage is more important, when the Mainboard are not connected and turns around 300v."` `C10`: `"450v is not necessary and Yes you can use Ceramic cap."`

* **#7 `drask`:** `"For C11, I use 2200uF - 25v and it's work perfectly. But if you want to be sure use 35v."` | `"R19, the unknown value is 9,1K, normally (I'm checking)"` | `"R17 50k, I use 51K in my unit."`

* **#8 `bernbrue`:** `"Attention, the numbering of components in the BOM is different from the numbering in the schematic."`

* **#19 `drask`:** `"Use 1/4 watt except for R22 and R27. For zener use 1,3w"`

* **#20 `bernbrue`:** `"R10 is part of the voltage divider (470K+470K+ 50-70K). Take any 1/4 watt resitor that sums up to about 1M. Zeners are 1N 4007. 1N 4003 will do as well. General power rating for resistors is 1/4 watt or higher, 2W resistors as named in the HT section."` *(Flag: BOM lists ZPY39 Zener 39V; bernbrue's "Zeners are 1N4007" likely mixes up rectifier diodes vs Zener — follow schematic/BOM.)*

* **#21 `drask`:** `"There is a little mistake on the PSU board. For the heaters, you need to inverse pin 2 and 3 of the LM350."`

* **#23 `bernbrue`:** `"100 uF/6V is correct! Preferably Low ESR, voltage can be higher. So any 100uF cap should work!"`

* **#25 `bernbrue`:** `"I would leave out C1 and R2, since these component build a zobel network for the original REDD47 mic transformer (1:7). You won't need it with the 1:1 line transformer."`

* **#27 `drask`:** Output pot = `"It's 22K log."`

* **#28 `jandoste`:** `"PSU board but R1[470R 2W] is smoking that I already changed TL783 and it's the same?"`

* **#29 `bernbrue`:** `"don't set the psu under power before all components are soldered in and at least one main board with the tubes plugged in is connected to the psu. Voltages will be much higher when the psu is not under load. Check AC coming from the transformer. It should not exceed 250-270V. If the problem is still there, you should take a 5W 470R."`

### Page 2 (Posts #31–#60, Sep 2012)

* **#32 `memestudio`:** `"checked the psu with a resistor load and it works. I have about 250V on the output."`

* **#37 `drask`:** `"Transformers secondary need to be => 250v - 0,1A // 9v 2,5a // 24v - 0,5A"`

* **#40 `kazper`:** Edcor `XPWR055-120/240` power tx; `WSM10K-10K` input; `XS1100` (or Lundahl `LL5402`) output.

* **#50 `kazper`:** Early claim `63V/100V` fine for mainboard film caps — **later overridden on Page 4!**

* **#60 `drask`:** `"Normally you'll have 350 360 volt on B+ whitout channels (260v +- with the channels)"`

### Page 3 (Posts #61–#90, Sep–Oct 2012)

* **#62 `drask`:** PSU `C5` `1uF/450V`: `Panasonic ECW-F2W105JA` (Farnell `1854917`).

* **#66–#69 `kazper` / `jandoste`:** Heater regulator thermal shutdown; root cause: `"The 6AS6s were wrong!"`

* **#73 `bernbrue`:** `"No, 63V is definately not ok."` (correcting `drask` #72).

* **#78 `bernbrue`:** Prototype chassis = `Modushop Pesante 2U`.

* **#80 `bernbrue`:** `"The Rude Tube has no VU meter. The 1mA meter shows the current, going through the 6AS6 tube, not the audio level."`

* **#85 `drask`:** Tubes used: `EH-6922 / E88CC` and `EH-EF86` (tube-town.net).

* **#86 `RATMNL`:** EU toroid `musikding.de` `230V-250V-9V-24V` (later discontinued, see `#202`).

### Page 4 (Posts #91–#120, Oct–Dec 2012)

* **#91 `memestudio`:** `"you must use at least 250V rating... I used 63V rated capacitors for the 470nF value and they failed so I have burned some pots because I have had some Hi voltage dc on them... Now I installed 250V rating capacitors in vertical position"`

* **#93 `bernbrue`:** `"All capacitors in the cathode section of each tube don't need to be high voltage caps. All DC blocking caps **must** be at least 250V or more. The caps in the B+ section must be 400V or more."`

* **#95 `bernbrue`:** `"In addition to that the caps C6,C8, C9 must stand at least 250V or more. For all other caps, C10-C14 as well, 65V is absolutely allright."`

* **#104 `bernbrue`:** Attachment `How to connect Power Transformers.gif` (26.9 KB).

* **#106 `bernbrue`:** `"Don't use the middle pin of the 3pin connector for 250V. You must use pin1 and 3 for the high voltage. You don't need a 250V centertapped secondary."`

* **#116 `bernbrue`:** `"make sure that you bridge the two contacts for the squish switch. C7 (C9 in the schematic) must have contact to ground."`

* **#117 `bernbrue`:** `"You forgot to bridge the pin 2-6 on the Lorlin switch (SWa)."`

* **#119 `bernbrue`:** Signal test routine; attachment `Rude Tube signal tests.JPG` (74.6 KB).

* **#120 `baadc0de`:** `"The 'manual' wants you to wire the drive pot as a variable resistor between ground and input to 6as6, neglecting the output from the EF86 section entirely for some reason."`

### Page 5 (Posts #121–#150, Dec 2012 – Oct 2014)

* **#123 `bernbrue`:** `"For the distortion switch you can't use an on/off/on switch. You need a three position toggle switch"` (`DP3T ON-Z-ON`).

* **#126 `bernbrue`:** EF86 triode mod: `"Remove R3 and C3 and connect G3 to anode. The EF86 will have less gain thus less distortion in the 6AS6 stage."`

* **#131 `baadc0de`:** `"drask board C7 for the LPF seems to work really nice with a 330pF styro. Sounds great, cuts out the annoying fizz, starting gently at about 5k, -6dB at about 12k."`

* **#136 `bernbrue`:** `"for the input transformer: connect transformer primary to TRin/in, connect transformer secondary to TRFin/out. for the output transformer: connect transformer primary to TROUT/in, connect transformer secondary to TROUT/out"`

* **#138 `bernbrue`:** Input `WSM10K/10K`: `"don't connect Pin 6 => MB 2 (Input transfo / OUT)."` Attached `XS1100 bottom view.JPG`.

* **#142 `bernbrue`:** Attachment `RT 3 pos schalter dpttononon.GIF` (11.7 KB).

* **#148 `Bobby Baird`:** `SQUISH` (jumper or 500k pot), `PAD` (SPDT), `DI` (unbalanced shorting jack: pad 1=GND/shield, pad 2=sleeve/tx sec, pad 3=tip/EF86; shorts 2–3 when no plug). Attached `W-SC-12A-T.GIF`.

* **#150 `Bobby Baird`:** Jensen `11P1` Zobel = `13k` + `620pF`.

### Page 6 (Posts #151–#180, Oct 2014)

* **#153 `Bobby Baird`:** `"R2 & C1 are to be omitted if using line level transformers."`

* **#163 `kambo`:** `XS1100` `4:1` wiring: `"short 2-4, short 1-5, and short 8-9, 7 and 10 out"`.

* **#171 `mrkrawn`:** Replaced Russian `6Ж2П-ЕВ` with Sylvania `6AS6` (remaining 23.3 dB attenuation was wiring/pots).

* **#175–#178 `mrkrawn` / `kambo`:** Pin-by-pin wiring table; `kambo` corrects `OVERDRIVE` pad 4 (`"connect middle left to top right"`).

* **#179 `kambo`:** Confirmed working build (`SM57`, line input, `"every function is working in first fire"`).

### Page 7 (Posts #181–#210, Oct 2014 – May 2015) — *Freshly Scraped*

* **#181 `bernbrue` (Oct 19, 2014):** `"Install the 1mA Meter. It's an essential part of the bias Sektion."`

* **#182 `mrkrawn` (Oct 19, 2014):** `"Problem solved by rewire pots and put a lorlin overdrive switch"`

* **#183 `mrkrawn` (Oct 19, 2014):** Reports unit working: `"Lm350 hot after 10 mn maybe need a cooler."` | `"I just rewire edcor output like input 1-2 output 7-8 this revomed a lot of noise."` | `"I've got a hum when i boost to the MAXIMUM So i need to fix that ."`

* **#188 `mrkrawn` (Oct 20, 2014):** Measured **Edcor `XS1100`** DC resistance:

  * Primary: `119ohm` (pins 1–2), `135ohm` (pins 4–5), `240ohm` (1–4 short)

  * Secondary: `78.2ohm` (pins 7–8), `70.6 ohm` (pins 9–10), `140ohm` (8–9 short)

  * `"If the goal is to down the volume i think i need 4:1 !"`

* **#189 `kambo` (Nov 2, 2014):** Finished 2nd channel: `"there was this squeaking/high pitch sound all over the place... appears to be, DI jack wasnt sorting .... and a faulty switch..."` Installed a pot instead of clean/drive/overdrive switch; bias on switch (`min, max, 0.4`); fixed 20 dB pad on input trx; removed peak modes; pent/tri switch.

* **#190 `bernbrue` (Nov 2, 2014):** `"There is a voltage divider (470K, 470K, 60K) before the 6AS6 stage. If you take out these resistors and install a 1Meg log pot instead, you are fine."`

* **#191 `kambo` (Nov 2, 2014):** `"EDIT : i actually removed voltage divider completely, and using only 1M Drive Pot. which is already in circuit."`

* **#196–#197 `SKJGProject` / `kambo` (Jan 18, 2015):** On `C7`: `"use anything to taste... original value is good for big fat snare/kick/bass... but, i totally removed it..."`

* **#198 `kambo` (Feb 3, 2015):** `"for heater regulator, i would recommend LM338 5amp for new builds. is way cooler (in temperature) and its direct replacement... its only 50 cent more (dont forget the pin swap in PCB)"`

* **#200–#201 `petermontg` / `bernbrue` (Feb 12, 2015):** PSU `C5` (`0,47uf 500v`): `"There will be 300- 350V unloaded, so 400V is minimum."`

* **#202–#206 `tonedude` / `bernbrue` (Mar 17, 2015):** Replacing discontinued musikding `230 > 250-9-24` tx: `https://www.don-audio.com/power-trafo-sec-220v-9v-5V` with 5V relays. `bernbrue`: `"Yes, 220V is a bit low, but will work fine!"`

* **#207 `bernbrue` (May 5, 2015):** `"In a distortion/saturation unit like the Rude Tube it seems a bit redundant to drive an input transformer into saturation, since the effect is just marginal."`

* **#208 `bernbrue` (May 5, 2015):** `"you can change the resistor value to your taste as long as the three resistors make 1M in total. You can take a 1M pot instead of the three resistors..."` High-boost mod: `"strap a cap (330pf or so) across the second 470k. Make it switchable and you get a nice extra touch of glare/sheen."`

* **#209 `kambo` (May 30, 2015):** **`"i realized my r22(6k8 2w) is burning hot... under the PCB is started to get black, and all color code on resistor already evaporated from the heat..."`** Attachment: `vstFX.png` (`17 KB`).

* **#210 `bernbrue` (May 30, 2015):** **`"The 6k8 should be a 3 or more watt resistor. Had the same problem. I used a 5W resistor. That helped."`**

### Page 8 (Posts #211–#240, May 2015 – Jan 2020) — *Freshly Scraped*

* **#211–#216, #219, #221 `kambo` (May–Jun 2015):** MIDI/VST-controlled stereo/mastering Rude Tube: `"i am using digital pots and relays, data sent over MIDI. and microprocessor..."` (`1M` pots on I2C, gain on SPI, switches on relays, Cubase `MIDI_Device` preset recall). Attachments: `front.JPG` (`1.2 MB`), `Screen Shot 2015-05-30 at 1.19.06 PM.png` (`104.1 KB`), `IMG_1132.JPG` (`1.7 MB`).

* **#217 `jordan s` (Jun 6, 2015):** `"Is there a definitive list of manual corrections? Seems like the manual and BOM might be riddled with errors if the posts in this thread are true."`

* **#218 `bernbrue` (Jun 6, 2015):** **`"Year, the 'manual' doesn't deserve its name. Unfortunately Drask seems to have disappeared and doesn't give any help. I recommend to build it strictly to the schematic. Keep in mind that one of the regulators pins must be turned around. Do the rest according to the schematic."`**

* **#223–#233 `djfatum` / `bernbrue` (Jul 2015):** Dual build showcase photos (external `proxy.imagearchive.com`).

* **#234 `andre tchmil` (Mar 25, 2017):** Asks what to substitute when leaving out the 1mA bias meter (no reply).

* **#235 `Bobby Baird` (Oct 7, 2019):** Build progress photo `IMG_1243_30.jpg` (`267.8 KB`).

* **#236 `xazrules` (Nov 26, 2019):** Asks about converting to guitar preamp with ECC82 output without oscillation (no reply).

* **#237–#239 `Bobby Baird` (Dec 2019 – Jan 2020):** Photos (`IMG_1525_30.jpg`, `IMG_1526_30.jpg`) + YouTube demo links (`lLQDYnfTGEU`, `KzM6vpOS97c`).

* **#240 `Bobby Baird` (Jan 22, 2020):** `"Project is finished. Electro Harmonix input and output tubes with Mullard 6AS6's. Cinemag cmli-15/15b on input, and Cinemag cm-2810 on output... Socketed all filter caps in the function section, so I can swap out caps to dial in peak filters. Added trimmers to r1, r11, r23, r28 to dial in tube stage gain to have even stereo image. Only real problem I had was one of the main boards had a lifted trace or something in the voltage divider overdrive section. It was displaying a high passed sound. I had to end up solder jumping 2 resistors to get it to work full bandwidth."` Attachment: `IMG_1579_30.jpg` (`373.6 KB`).

### Page 9 (Posts #241–#245, Mar 2021 – Oct 2026) — *Freshly Scraped*

* **#241 `Jarno` (Mar 19, 2021):** `"Does anyone have the build info for these boards? Links are all dead :P"`

* **#242 `danjgoff` (Mar 28, 2023):** `"Sounds sick. Nice work! Do you still have the build docs for this?"`

* **#243 `ToBSn` (Dec 6, 2025; last edited Dec 30, 2025):** **`"Recovered files from the first post"`** — re-uploads all 7 original build files:

  * `Rude Tube Manual Build MAJ1 V1.0 Mainboard BOM.png` (`1.7 MB`)

  * `Rude Tube Manual Build MAJ1 V1.0 Mainboard.png` (`4.5 MB`)

  * `Rude Tube Manual Build MAJ1 V1.0 PSU BOM.png` (`1,005.4 KB`)

  * `Rude Tube Manual Build MAJ1 V1.0 PSU.png` (`3 MB`)

  * `Rude Tube PSU.png` (`3.2 MB`)

  * `Rude Tube Schematic.png` (`2.2 MB`)

  * `Rude Tube Front Panel.fpd.txt` (`3.3 KB`)

* **#244 `ToBSn` (Dec 30, 2025):** **`"Being rude for the end of the year..."`** — uploads `RudeSet.jpeg` and `Main+PSU BOM.pdf` (`162.5 KB`, already verified in unified archive).

* **#245 `jamad` (Oct 28, 2026):** `"did it work? and if so where did you get your boards from?"` *(latest post on thread as of Dec 2026)*