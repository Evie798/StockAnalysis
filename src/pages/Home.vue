<script setup>
import { ref, onMounted } from 'vue'
import BurgerMenu from '../components/BurgerMenu.vue'



const stocks = ref([
    { name: 'Apple', ticker: 'AAPL' },
    { name: 'Google', ticker: 'GOOG' },
    { name: 'Tesla', ticker: 'TSLA' }
])





</script>
<template>
<BurgerMenu/>


    <ul>
        <li v-for="stock in stocks" :key="stock.ticker">
            <a :href="'/stock/' + stock.ticker"> 
                {{ stock.name }}
            
            <img class="icon" :src="'https://logoapi.sh/ticker/' + stock.ticker + '.svg'"></img></a>
        </li>
    </ul>

    
</template>