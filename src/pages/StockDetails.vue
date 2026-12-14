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

//buttons on sidebar
const showHistory = ref(true);
const showPred = ref(false);
const showRanges = ref(false);
const showAll = ref(false);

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

function toggle(val){
    showHistory.value = false;
    showPred.value = false;
    showRanges.value = false;
    showAll.value = false;

    switch (val) {
        case 'showHistory':
            showHistory.value = true;
            
            break;
        case 'showPred':
            showPred.value= true;
            break;
        case 'showRanges':
            showRanges.value = true;
            break;
        case 'showAll':
            showAll.value = true;
            break;        
        default:
            break;
    }
    };
</script>

<template>
    <BurgerMenu/>
    <div class="sidenav">
        <button v-on:click="toggle('showHistory')">
    <a>Current Prices</a>
        </button>
        <button v-on:click="toggle('showPred')">
    <a>Future Prices</a>
        </button>
        <button v-on:click="toggle('showRanges')">
    <a>Price Ranges</a>
        </button>
        <button v-on:click="toggle('showAll')">
    <a>Combined Chart</a>
        </button>
    </div>

      <StockChart
    v-if="stockData && showHistory"
    :data="stockData"
    :ticker="ticker"
  />
  <StockChart
    v-if="predictionResultJSON && showPred"
    :data="predictionResultJSON"
    :ticker="'prediction'"
  />


</template>