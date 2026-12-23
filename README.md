# Try-on mirror

A live virtual try-on mirror in the browser. The camera feed is mirrored, MediaPipe tracks your body, and a 3D garment is rigged and fitted to you as you move, close up or far away. An optional AI mode (Decart Lucy VTON) redraws the video with you wearing the garment, side by side with the 3D view.

## Run it
- 3D only: open `dist/try-on-mirror.html` in Chrome or Edge and press Camera.
- With AI mode: `DECART_API_KEY=your_key node dist/server.mjs`, then open http://localhost:8080. The server mints short-lived tokens so your key stays out of the page. AI mode costs about $0.02 per second while it runs.

## Add your own 3D garments
Press "+ 3D" in the garment rail or drop files on the mirror: GLB/GLTF (best), FBX, OBJ + MTL, or a .zip with the model and textures. The page turns the model upright, scales it, finds the shoulders and sleeves from its shape, and gives it the same body rig as the built-in shirt. Works for tops (T-shirts, shirts, polos, hoodies, jackets) modelled in a T-pose or A-pose. Garments are saved in the browser (IndexedDB). "Turn around" and "Upside down" fix models that load facing the wrong way.

## Layout
- `src/try-on-mirror.src.html` page source (Three.js 0.170, MediaPipe tasks-vision 0.10.21 from jsdelivr)
- `src/shirt_data.js` built-in shirt mesh and textures (base64)
- `build.py` inlines the shirt data into `dist/try-on-mirror.html`
- `dist/server.mjs` zero-dependency Node 18+ server with the token endpoint
- `dist/decart-sdk.js` bundled @decartai/sdk 0.3.0 (ESM)
- `tools/` the scripts used to convert the FBX shirt (weld seams, paint sleeve weights, pack)
