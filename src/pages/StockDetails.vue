<script setup>
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import StockChart from '../components/StockChart.vue'
import BurgerMenu from '../components/BurgerMenu.vue'
import {processData,performAnalysis} from '../JS/stockAnalytics.js'


const route = useRoute();

const ticker = route.params.ticker;
const urlParams = new URLSearchParams(window.location.search);

const model = urlParams.get('model');



const stockData = ref(null);
const predictionResultJSON = ref(null);
const predAnalytics = ref(null);

onMounted(async () => {
    if (!ticker) return;
    

    
    // calling the model via API
    const responsePrediction = await fetch(
        `/api/stock/model?stock=${encodeURIComponent(ticker)}&model=${encodeURIComponent(model)}`
    );
    if (!responsePrediction.ok) {
            throw new Error(`HTTP error: ${responsePrediction.status}`);
        }
    
    // get prediction and convert to JSON
    const predictionResult = await responsePrediction.json();
    console.log("The prediction:",predictionResult) //logging and testing for now
    const lastDate = Object.keys(predictionResult["stock_data"]["Time Series (Daily)"]).sort().at(-1);
    predictionResultJSON.value = processData(lastDate,predictionResult["prediction"]);
    console.log("JSON pred:", predictionResultJSON.value);

    // get stock data to JSON
    const timeSeries = predictionResult["stock_data"]["Time Series (Daily)"];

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
            
    // perform stock Analysis
    predAnalytics.value=performAnalysis(predictionResultJSON.value);
    console.log("Analytics:",Object.keys(predAnalytics.value));
})
</script>

<template>
    <BurgerMenu/>
    <div class="sidenav">
    <a href="#">About</a>
    <a href="#">Services</a>
    <a href="#">Clients</a>
    <a href="#">Contact</a>
    </div>

      <StockChart
    v-if="stockData"
    :data="stockData"
    :ticker="ticker"
  />
  <StockChart
    v-if="predictionResultJSON"
    :data="predictionResultJSON"
    :ticker="'prediction'"
  />


</template>