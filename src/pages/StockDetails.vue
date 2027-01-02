<script setup>
import { ref, onMounted, withDirectives } from 'vue';
import { useRoute } from 'vue-router';
import StockChart from '../components/StockChart.vue'
import BurgerMenu from '../components/BurgerMenu.vue'
import LineChart from '../components/LineChart.vue'
import Sidebar from '../components/Sidebar.vue'
import {processData,performAnalysis, combineData} from '../JS/stockAnalytics.js'


const route = useRoute();

// get ticker to load
const ticker = route.params.ticker;
const urlParams = new URLSearchParams(window.location.search);

// get url params, model defines model, dec says decision or not
const model = urlParams.get('model');
const dec = urlParams.get('dec');
const checked = ref(false);

// refs for plotting
const stockData = ref(null);
const predData = ref(null);
const predAnalytics = ref(null);
const plotted_arrays= ref(null);
// ref for decisions
const decision = ref(dec=='true')

//buttons on sidebar
const showHistory = ref(true);
const showPred = ref(false);
const showRanges = ref(false);
const showEMA12 = ref(false);
const showAll = ref(false);

// calling the API for model data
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
    console.log("massive array:",stockData.value);
            
    // perform stock Analysis
    predAnalytics.value = performAnalysis(stockData.value.both);

    plotted_arrays.value={
        prices:{
        pred:stockData.value.prediction,
        both:stockData.value.both,},
        analytics:{
        pred: performAnalysis(stockData.value.prediction),
        both: performAnalysis(stockData.value.both)}
    };
    predData.value = plotted_arrays.value.prices.pred;
})
/** switch the plotted array between both and predicted 
 * @param {bool} checked the checkbox value
*/
function setArray(checked){
    if (checked){
        predData.value=plotted_arrays.value.prices.both;
        predAnalytics.value=plotted_arrays.value.analytics.both;
    }
    else{
        predData.value=plotted_arrays.value.prices.pred;
        predAnalytics.value=plotted_arrays.value.analytics.pred;
    }
}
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
      <StockChart class="StockChart"
    v-if="stockData && showHistory"
    :data="stockData.history"
    :ticker="ticker"
  />
  <!-- Model Prediction-->
  <StockChart class="StockChart"
    v-if="stockData && showPred"
    :data="predData"
    :ticker="'prediction'"
  />
  <!-- Price ranges-->
  <LineChart class="StockChart"
  v-if="predAnalytics && showRanges"
  :data="predAnalytics.range"
  :ticker="ticker"
  />
  <!-- EMA12-->
  <LineChart class="StockChart"
  v-if="predAnalytics && showEMA12"
  :data="predAnalytics.EMA12"
  :ticker="ticker"
  />
<!-- decision output TO BE FINISHED-->
<div v-if="decision && stockData">
     <p>{{ stockData.prediction }}</p>
</div>

<div v-if="!decision">
  <input v-model="checked" type="checkbox" name="check" @change="setArray(checked)"/>
  <label for="check">add historic data to Analysis</label>
</div>
</template>