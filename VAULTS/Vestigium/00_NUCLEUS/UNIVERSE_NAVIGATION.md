---
type: guide
status: active
created: 2026-12-18
updated: 2026-12-18
tags: [universe, navigation, obsidian]
---

# Universe navigation

The VESTIGIUM Universe plugin opens an animated 3D atlas inside Obsidian. Run **Vestigium Universe: Open Vestigium** from the command palette or use the VESTIGIUM ribbon icon.

## Explore

- Drag to orbit, Shift-drag or right-drag to pan, and scroll to zoom.
- Select a star to inspect its file and connected notes. Double-click or choose Focus to travel to it.
- Spiral names appear when you click their colored surface or center. File names appear when you select a star. The canvas uses plain colored text without label boxes.
- Use the search field to find a file. Choose a region or a core space from the bottom navigation.
- Switch between the Logo, Galaxy and Helix views with the view button. Logo is the default. Motion, Links and Dust control the visual layers.
- Use Inspector to show or hide the information panel. Activity displays recorded messages when available.
- Overview returns to the full atlas. With the canvas focused, Home resets the view and plus or minus zooms.

## Visual design

Each vault is one galaxy. Its regions are the top-level folders, or the `sections` rules in the plugin's `vault.json`. Colours, title and regions are set per vault in that file.

The atlas combines an orbital arrangement with a vertical helix. Colored regions, fine dust, slowly moving filaments and bright centers distinguish the spaces. Stars represent vault files and files in the vault. Dust and filaments are decorative. Link lines use resolved vault links and embeds. Selecting a file highlights its available connections. 

## Implementation

The desktop plugin lives in `.obsidian/plugins/vestigium-universe/`. JavaScript uses Canvas 2D perspective projection and Obsidian APIs. CSS styles the atlas controls. The mirrored catalog was retired. Recorded activity integration remains in place.

## Related

[[VESTIGIUM Home]] · [[VESTIGIUM Working Protocol]]
