<script setup>
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import StockChart from '../components/StockChart.vue'

const message = ref('Welcome to the Website');

const stocks = ref([
    { name: 'Apple', ticker: 'AAPL' },
    { name: 'Google', ticker: 'GOOG' },
    { name: 'Tesla', ticker: 'TSLA' }
]);
const route = useRoute();

const ticker = route.params.ticker;
const selectedStock = new URLSearchParams(
    window.location.search
).get('stock');


const stockData = ref(null);

onMounted(async () => {
    if (!ticker) return
    console.log("requesting data for "+ticker)

    const response = await fetch(
        `/api/stock?stock=${encodeURIComponent(ticker)}`
    )
    if (!response.ok) {
            throw new Error(`HTTP error: ${response.status}`);
        }
    

    stockData.value = await response.json()
    console.log(stockData.value)
})
</script>

<template>
    <h1>{{ message }}</h1>

      <StockChart
    v-if="stockData.length"
    :data="stockData"
    :ticker="ticker"
  />
</template>