import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react-swc'
import tailwindcss from '@tailwindcss/vite'
import { VitePWA } from 'vite-plugin-pwa'
// https://vitejs.dev/config/
export default defineConfig({
  server: {
    host: '0.0.0.0',
    port: 5173,
    watch: {
      ignored: [
        '**/playwright-report/**',
        '**/test-results/**',
        '**/.playwright-artifacts*/**',
        '**/caps-ai-backend/**',
        '**/curriculum_source_files/**',
        '**/curriculum_docs/**',
        '**/.git/**',
      ],
    },
    proxy: {
      '/api': {
        target: 'http://localhost:5001',
        changeOrigin: true,
      },
    },
  },
  plugins: [
    react(),
    tailwindcss(),
    VitePWA({
      registerType: 'autoUpdate',
      includeAssets: ['favicon.ico', 'favicon.svg', 'fundile-favicon.svg', 'robots.txt', 'pwa-192x192.png', 'pwa-256x256.png', 'pwa-512x512.png', 'pwa-maskable-192x192.png', 'pwa-maskable-512x512.png', 'apple-touch-icon.png'],
      manifestFilename: 'manifest.json',
      manifest: {
        name: 'Fundile — Personal Learning Management System',
        short_name: 'Fundile',
        description: '100% Aligned with South African National Curriculum Standards for Grades 7–12',
        theme_color: '#13519C',
        background_color: '#13519C',
        display: 'standalone',
        orientation: 'any',
        start_url: '/',
        scope: '/',
        icons: [
          {
            src: '/pwa-256x256.png',
            sizes: '256x256',
            type: 'image/png',
            purpose: 'any'
          },
          {
            src: '/pwa-512x512.png',
            sizes: '512x512',
            type: 'image/png',
            purpose: 'any'
          },
          {
            src: '/pwa-192x192.png',
            sizes: '192x192',
            type: 'image/png',
            purpose: 'any'
          },
          {
            src: '/pwa-maskable-512x512.png',
            sizes: '512x512',
            type: 'image/png',
            purpose: 'maskable'
          },
          {
            src: '/pwa-maskable-192x192.png',
            sizes: '192x192',
            type: 'image/png',
            purpose: 'maskable'
          }
        ]
      },
      workbox: {
        maximumFileSizeToCacheInBytes: 6 * 1024 * 1024, // 6 MB
        globPatterns: ['**/*.{js,css,html,ico,png,svg,woff,woff2,ttf}'],
        navigateFallback: '/index.html',
        runtimeCaching: [
          {
            urlPattern: ({ request }) => request.destination === 'font',
            handler: 'CacheFirst',
            options: {
              cacheName: 'fonts-cache',
              expiration: {
                maxEntries: 40,
                maxAgeSeconds: 60 * 60 * 24 * 365,
              },
            },
          },
          {
            urlPattern: ({ url }) => url.pathname.startsWith('/diagrams/'),
            handler: 'CacheFirst',
            options: {
              cacheName: 'diagrams-plates-cache-v1',
              expiration: {
                maxEntries: 120,
                maxAgeSeconds: 60 * 60 * 24 * 90,
              },
            },
          },
        ],
      },
      devOptions: {
        enabled: false,
      },
    }),
  ],
  esbuild: {
    pure: ['console.log', 'console.debug'],
    drop: ['debugger'],
  },
  build: {
    sourcemap: false,
    rollupOptions: {
      output: {
        manualChunks(id) {
          const normId = id.replace(/\\/g, '/');
          if (normId.includes('node_modules/')) {
            if (normId.includes('three')) {
              return 'vendor-three';
            }
            if (normId.includes('jsxgraph')) {
              return 'vendor-jsxgraph';
            }
            if (normId.includes('katex')) {
              return 'vendor-katex';
            }
            if (normId.includes('firebase')) {
              return 'vendor-firebase';
            }
            if (normId.includes('framer-motion')) {
              return 'vendor-motion';
            }
            if (normId.includes('lucide-react')) {
              return 'vendor-icons';
            }
            if (normId.includes('react') || normId.includes('react-dom') || normId.includes('scheduler')) {
              return 'vendor-react';
            }
          }
          if (normId.includes('/src/curriculumData')) {
            return 'data-curriculum';
          }
          if (normId.includes('/src/data/mock/')) {
            return 'data-mock-school';
          }
          if (normId.includes('/src/components/workspace/modalities/diagram_bank/')) {
            return 'workspace-diagrams';
          }
          if (normId.includes('/src/components/workspace/shared/mathx/')) {
            return 'workspace-mathx';
          }
          if (normId.includes('/src/components/workspace/grade') || normId.includes('/src/components/math/') || normId.includes('/src/components/visual-aids/')) {
            return 'workspace-legacy-grades';
          }
          if (normId.includes('/src/components/ui/landing/') || normId.includes('/src/components/ui/LandingPage') || normId.includes('/src/components/ui/SubscriptionPage')) {
            return 'public-landing';
          }
          if (normId.includes('/src/components/workspace/UniversalWorkspace') || normId.includes('/src/components/workspace/modalities/LedgerModalityRenderer')) {
            return 'workspace-universal';
          }
          if (normId.includes('/src/components/forms/') || normId.includes('/src/components/exam/') || normId.includes('/src/components/curriculum/')) {
            return 'legacy-forms-exams';
          }
        },
      },
    },
    chunkSizeWarningLimit: 1200,
  },
})