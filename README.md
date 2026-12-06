# The World in One Day — Saturday, 5 December 2026

One image summing up the world's news of Saturday, 5 December 2026:
30 stories across 6 regions, with a date-check box and a dated timeline strip.

- Lead: Bitcoin falls below $50,000 for the first time since 2024
  (down 4.3% to $49,597; crypto market cap below $2 trillion) as US
  stocks plunge on a weak jobs report and Nvidia delaying its filing;
  gold rises 1% to $3,769 as the haven.
- Also: 5 killed in a blast at Russia's Sarov nuclear research centre;
  Putin says Russia will take Donbas by force; the US is reported to
  be delaying 60 Patriot missiles for Ukraine; India's central bank
  hikes its rate to 6%; the US hits a second Iranian sea drone in the
  Strait of Hormuz; Israel approves a 500-strong Gaza stabilisation
  force; Kim Jong Un returns home after his first state visit to
  China in 15 years.
- 23 more stories from Cuba to Canada, plus chess and football.
  Events from 2–4 Dec are dated in the timeline or in their card,
  never presented as 5 Dec headlines.

## Build

`draw.py` (Python 3, Pillow, DejaVu/Liberation fonts) draws `entry.png`
(1024×1024, under 1 MiB, byte-identical on every run). `main.ts` (Node 22,
standard library only) copies it to the output directory.

```sh
python3 draw.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Facts were researched from AP, Reuters and AFP wires, the UN, the RBI
and national wires on the morning of 5 December 2026. See PREP.md.
