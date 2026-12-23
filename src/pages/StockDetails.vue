<script setup>
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import StockChart from '../components/StockChart.vue'
import BurgerMenu from '../components/BurgerMenu.vue'
import LineChart from '../components/LineChart.vue'
import Sidebar from '../components/Sidebar.vue'
import {processData,performAnalysis, combineData} from '../JS/stockAnalytics.js'


const route = useRoute();

const ticker = route.params.ticker;
const urlParams = new URLSearchParams(window.location.search);

const model = urlParams.get('model');



const stockData = ref(null);
const predAnalytics = ref(null);

//buttons on sidebar
const showHistory = ref(true);
const showPred = ref(false);
const showRanges = ref(false);
const showEMA12 = ref(false);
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
    console.log("response:",predictionResult);
    
    // make large Array
    stockData.value=combineData(predictionResult);
    console.log(stockData.value);
            
    // perform stock Analysis
    predAnalytics.value = performAnalysis(stockData.value.both);
})
/** sidebar logic
 * @param {string} val chooses which ref to display, sets all else to false.
 */
function toggle(val){
    showHistory.value = false;
    showPred.value = false;
    showRanges.value = false;
    showEMA12.value = false;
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
        case 'showEMA12':
            showEMA12.value = true; 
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
    <Sidebar @toggle="toggle"/>
    <!--API Stock History-->
      <StockChart
    v-if="stockData && showHistory"
    :data="stockData.both"
    :ticker="ticker"
  />
  <!-- Model Prediction-->
  <StockChart
    v-if="stockData && showPred"
    :data="stockData.prediction"
    :ticker="'prediction'"
  />
  <!-- Price ranges-->
  <LineChart
  v-if="predAnalytics && showRanges"
  :data="predAnalytics.range"
  :ticker="ticker"
  />
  <!-- EMA12-->
  <LineChart
  v-if="predAnalytics && showEMA12"
  :data="predAnalytics.EMA12"
  :ticker="ticker"
  />


</template>