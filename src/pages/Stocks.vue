<script setup>
import { ref, onMounted } from 'vue'

const message = ref('Welcome to the Website')

const stocks = ref([
    { name: 'Apple', ticker: 'AAPL' },
    { name: 'Google', ticker: 'GOOG' },
    { name: 'Tesla', ticker: 'TSLA' }
])

const selectedStock = new URLSearchParams(
    window.location.search
).get('stock')

const stockData = ref(null)

onMounted(async () => {
    if (!selectedStock) return

    const response = await fetch(
        `/api/stock?stock=${encodeURIComponent(selectedStock)}`
    )

    stockData.value = await response.json()
})
</script>

<template>
    <h1>{{ message }}</h1>

    <ul>
        <li v-for="stock in stocks" :key="stock.ticker">
            <a :href="'/?stock=' + stock.ticker">
                {{ stock.name }}
            </a>
        </li>
    </ul>

    <div v-if="stockData">
        <h2>Selected stock: {{ stockData.ticker }}</h2>
    </div>
</template>