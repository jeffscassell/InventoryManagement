import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {  // vite's development server
    proxy: {  // proxy settings within the server
      "/api": {  // routes starting with /api
        target: "http://localhost:5000",  // rewrite to target this address (python's Flask development server)
        // changeOrigin: true  // unnecessary, but changes where the request is coming from (useful for CORS)
      }
    }
  }
})
