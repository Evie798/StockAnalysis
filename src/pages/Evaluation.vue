<script setup>
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import BurgerMenu from '../components/BurgerMenu.vue'
import LineChart from '../components/LineChart.vue'
import {processEvalData} from '../JS/stockAnalytics.js'

// get ticker
const route = useRoute();
const ticker = route.query.ticker;
const model = route.query.model;

const data = ref(null); 

// retrieve Data
onMounted(async () => {
    if (!ticker) return;
    const responseEval = await fetch(
        `/eval/stock/model?stock=${encodeURIComponent(ticker)}&model=${encodeURIComponent(model)}`
    );
    if (!responseEval.ok) {
            throw new Error(`HTTP error: ${responseEval.status}`);
        }
    const result = await responseEval.json();
    data.value=processEvalData(result)
    // Debugging
    console.log("Query returned: ",result);    
    console.log("Processed query: ",data.value);
    })

</script>
<template>
    <BurgerMenu/>
    <h2> What is the difference between the real and the predicted stock data?</h2>
    <LineChart v-if='data'
    :data='data.difference'
    :ticker='ticker'
    />
    <h2> How often is our model correct about the direction (price going up or down?)</h2>
    <LineChart v-if='data'
    :data='data.direction'
    :ticker='ticker'
    />

</template>