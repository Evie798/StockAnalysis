<script setup>
import { ref, onMounted } from 'vue'
import BurgerMenu from '../components/BurgerMenu.vue'
import StockSearch from '../components/StockSearch.vue'


const query= ref(null); 
query.value = "";
const stocks = ref(null);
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
<StockSearch/>
    
</template>