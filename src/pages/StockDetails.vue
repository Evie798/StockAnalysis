<script setup>
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import StockChart from '../components/StockChart.vue'
import BurgerMenu from '../components/BurgerMenu.vue'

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
    console.log("requesting data for "+ticker);
    if (!ticker) return;
    

    const response = await fetch(
        `/api/stock?stock=${encodeURIComponent(ticker)}`
    );
    if (!response.ok) {
            throw new Error(`HTTP error: ${response.status}`);
        }
    

    const result = await response.json();

    console.log("Full API response:", result);
    console.log("Available keys:", Object.keys(result));
    const timeSeries = result["Time Series (Daily)"];

        stockData.value = Object.entries(timeSeries).map(
            ([date, values]) => ({
                date,
                open: Number(values["1. open"]),
                high: Number(values["2. high"]),
                low: Number(values["3. low"]),
                close: Number(values["4. close"]),
                volume: Number(values["5. volume"])
            })
        ).reverse();
})
</script>

<template>
    <BurgerMenu/>

      <StockChart
    v-if="stockData"
    :data="stockData"
    :ticker="ticker"
  />
</template>