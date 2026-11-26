<script setup>
import { ref, onMounted } from 'vue'

const message = ref('Welcome to the Website')

const stocks = ref([
    { name: 'Apple', ticker: 'AAPL' },
    { name: 'Google', ticker: 'GOOG' },
    { name: 'Tesla', ticker: 'TSLA' }
])



</script>

<template>
    <h1>{{ message }}</h1>

    <ul>
        <li v-for="stock in stocks" :key="stock.ticker">
            <a :href="'/stock/' + stock.ticker"> 
                {{ stock.name }}
            </a>
        </li>
    </ul>

    
</template>