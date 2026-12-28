# AtomicModules

Modules for [Atomic Chat UI](https://derm-ic.github.io/AtomicWorkshop/mods.html). The game lists them under Settings › Modules › Install modules.

## Add or change one

1. Make it in the game (Modules › Make one), then File › Copy.
2. Save it here as `modules/<its id>.json`. For a change, raise its `version`: people who have it are offered the update.
3. Run `python3 make-index.py`, or add its line to `index.json` by hand.
4. Push to `main`.

`index.json` is what the game reads:

```json
{
  "format": 1,
  "modules": [
    { "id": "skyblock", "name": "Skyblock", "version": "2.1", "author": "...", "description": "...", "servers": ["skyblock.net"], "file": "modules/skyblock.json" }
  ]
}
```

A module without `servers` is for every server. What can be in one: [the guide](https://derm-ic.github.io/AtomicWorkshop/modules.html).
