import { createRouter, createWebHistory } from 'vue-router';

import Home from './pages/Home.vue';
import Stocks from './pages/Stocks.vue';
import StockDetails from './pages/StockDetails.vue';
import Models from './pages/Models.vue'

const routes = [
    {
        path: '/',
        component: Home
    },
    {
        path: '/stocks',
        component: Stocks
    },
    {
        path: '/stock/:ticker',
        component: StockDetails
    },
    {
        path: '/models',
        component: Models
    }
];

const router = createRouter({
    history: createWebHistory(),
    routes
});

export default router;