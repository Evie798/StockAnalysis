<script setup>
import { ref, onMounted } from 'vue'
import BurgerMenu from '../components/BurgerMenu.vue'


const query= ref(null) 
query.value = ""
const stocks = ref(null)
onMounted(async () => {
    console.log("requesting data from DB"); // call regular stock data
    

    
    // calling the Database for a list of all trained on stocks
    const responseDB = await fetch(
        `/db/stocklist?query=${encodeURIComponent(query.value)}`
        
    );
    if (!responseDB.ok) {
            throw new Error(`HTTP error: ${responseDB.status}`);
        }    
    stocks.value = await responseDB.json();
    console.log(stocks.value[0]);    
});
async function searchDB(){
    const responseDB = await fetch(
        `/db/stocklist?query=${encodeURIComponent(query.value)}`
        
    );
    if (!responseDB.ok) {
            throw new Error(`HTTP error: ${responseDB.status}`);
        }    
    stocks.value = await responseDB.json();
}





</script>
<template>
<BurgerMenu/>
<input v-model="query.value" placeholder="Search.." v-on:keyup.enter="searchDB">
<button v-on:click="searchDB"></button>


    <ul>
        <li v-for="stock in stocks"">
            <a :href="'/stock/' + stock.ticker"> 
                {{ stock.company_name }}
            
            <img class="icon" :src="'https://logoapi.sh/ticker/' + stock.ticker + '.svg'"></img></a>
        </li>
    </ul>

    
</template>