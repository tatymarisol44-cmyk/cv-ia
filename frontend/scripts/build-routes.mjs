import { copyFile, mkdir } from 'node:fs/promises';

// Keep the existing React stack and provide a physical route for static previews.
await mkdir(new URL('../dist/studio/', import.meta.url), { recursive: true });
await copyFile(new URL('../dist/index.html', import.meta.url), new URL('../dist/studio/index.html', import.meta.url));
