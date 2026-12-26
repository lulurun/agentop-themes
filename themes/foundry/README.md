# Foundry

Foundry is an agentop theme with dark graphite and light blue-grey palettes,
blue accents, and rounded controls. It comes in three files.

| File | Theme | Needs |
|---|---|---|
| [foundry-glass.json](foundry-glass.json) | **Foundry Glass** (id `foundry-glass`) | an agentop with schema-5 themes (floating panels over the canvas gradient) |
| [foundry-glass-docked.json](foundry-glass-docked.json) | **Foundry Glass Docked** (id `foundry-glass-docked`) | an agentop with schema-4 themes (canvas gradient, glass panels and workbench glass, panels docked to the window edges) |
| [foundry.json](foundry.json) | **Foundry** (id `foundry`) | agentop 2ff606b or later; flat panels, no canvas |

Foundry Glass paints a colour gradient canvas, with a blue bloom at the top
left, a violet bloom at the top right and a teal bloom along the bottom, behind
translucent header, side panels, tab strips, workbench content and dialogs, in
both dark and light, so the blooms show across the central work area. Terminal
panes, source views, inputs and menus stay opaque, as agentop requires. An
agentop that predates schema 4 refuses both Foundry Glass files with a "made
for a newer agentop" notice, so use `foundry.json` there.

In Foundry Glass the header, the side panels and the middle panel float as
rounded panels (22 px corners) with a 12 px margin at the window edges and
28 px gaps between them, so the gradient shows around every panel; each panel
has a faint 1 px rim and a soft drop shadow. On windows narrower than 900 px,
and with forced colours, agentop shows the standard docked layout instead.
An agentop that has schema-4 themes but not schema 5 refuses
`foundry-glass.json`; use `foundry-glass-docked.json` there. It is the same
theme with the panels docked to the window edges. The ids are all different,
so every file can be installed side by side.

Save a file locally. In the agentop viewer, open **Settings → Import theme…**,
choose the file, then press **Confirm** within 15 seconds. Use **Appearance** to
switch between dark and light, and **Theme** to switch between themes.

All three files embed the Latin subset of Inter at weights 400, 500, and 600 under the
[SIL Open Font License 1.1](LICENSE-Inter.txt). They contain no images.

`foundry-glass.json` and `foundry-glass-docked.json` are generated from the same palette as `foundry.json`, with
the tokens retuned so that text stays readable over the worst case of gradient
and glass, as the importer checks.
