import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
// base relatif: situs bisa dipasang di alamat mana pun, termasuk aqillanauval.github.io/SALVIA/
export default defineConfig({ base: './', plugins: [react()], build: { chunkSizeWarningLimit: 900 }, optimizeDeps: { include: ['vanta/dist/vanta.waves.min'] }, server: { port: 5199, strictPort: true } });
