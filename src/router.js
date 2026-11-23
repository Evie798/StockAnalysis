import { createRouter, createWebHistory } from 'vue-router';

import Home from './pages/Home.vue';
import Stocks from './pages/Stocks.vue';
import StockDetails from './pages/StockDetails.vue';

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
    }
];

const router = createRouter({
    history: createWebHistory(),
    routes
});

export default router;