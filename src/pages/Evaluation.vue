<script setup>
import { ref, onMounted } from 'vue';
import { useRoute } from 'vue-router';
import BurgerMenu from '../components/BurgerMenu.vue'
import LineChart from '../components/LineChart.vue'

// get ticker
const route = useRoute();
const ticker = route.query.ticker;
const model = route.query.model;

const test = ref(null); 

onMounted(async () => {
    if (!ticker) return;
    console.log('calling...')
    

    
    // calling the model via API
    const responseEval = await fetch(
        `/eval/stock/model?stock=${encodeURIComponent(ticker)}&model=${encodeURIComponent(model)}`
    );
    if (!responseEval.ok) {
            throw new Error(`HTTP error: ${responseEval.status}`);
        }
    const result = await responseEval.json();
    console.log(result);    
    test.value=result;
    })

</script>
<template>
    <BurgerMenu/>
    <p v-if='test'> it worked!</p>

</template>