import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import router from './router.js';
import CanvasJSStockChart from '@canvasjs/vue-stockcharts';

createApp(App).use(router).use(CanvasJSStockChart).mount('#app')
