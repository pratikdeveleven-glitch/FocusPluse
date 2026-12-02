/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: { extend: {
    colors: {
      bg:'#0f131c', panel:'#181b25', card:'#1c1f29', raised:'#262a34', high:'#31353f',
      ink:'#dfe2ef', muted:'#c7c4d7', faint:'#908fa0', primary:'#c0c1ff',
      violet:'#d0bcff', cyan:'#4cd7f6', indigo:'#8083ff', purple:'#571bc1'
    },
    fontFamily: {
      sans:['Plus Jakarta Sans','sans-serif'],
      display:['Space Grotesk','sans-serif'],
      mono:['JetBrains Mono','monospace']
    },
    boxShadow: { glow:'0 0 18px rgba(128,131,255,.24)', cyan:'0 0 18px rgba(76,215,246,.2)' }
  }},
  plugins: []
}
