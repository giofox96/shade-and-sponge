import { createApp } from 'vue'
import App from './App.vue'
import './style.css'
import { startI18n, lang } from './i18n.js'

createApp(App).mount('#app')
document.documentElement.lang = lang.value
startI18n()
