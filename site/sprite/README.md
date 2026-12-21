# Sprite (vendored)

`sprite.js` and `sprite.css` are unmodified copies of
[luishowin/sprite](https://github.com/luishowin/sprite), MIT licensed.

- Source commit: `cb84e15` on branch `site-script` (21 December 2026), on top of `559a856`
- Upstream version: Sprite 3, unreleased: the rounded-triangle body, poses and introduction,
  and a site's own offline script (`dialogues`, `fallbacks`)
- Fonts: [`../fonts/sprite.css`](../fonts/sprite.css) serves Oi and IBM Plex Mono from this site, so
  Sprite does not fetch its name font from Google
- Configuration for this site: [`../sprite-config.js`](../sprite-config.js)

To update:

```bash
cd /path/to/sprite
git pull
cp sprite.js sprite.css /path/to/essential-os/site/sprite/
```

The compact launcher is styled in `../styles.css`, not here. Then update the commit hash above and test the widget locally. Do not edit the
vendored files: site copy belongs in `sprite-config.js`, and behaviour belongs
upstream.

`index.html` sets a small fail-closed `SPRITE_CONFIG` before loading
`sprite-config.js`, so a missing config file leaves the widget offline rather
than falling back to Sprite's Beben defaults. Keep that guard in place.
