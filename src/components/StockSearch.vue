<script setup>
import {ref, onMounted} from 'vue'
import {useRoute} from 'vue-router'

// get dir value: decides whether to go to Evaluation or StockDetails
const route = useRoute();
const dir = route.query.dir;

// get query for SQL 
const query= ref(null); 
query.value = "";

// ref to store DB query in
const stocks = ref(null);

// get Data from DB
onMounted(async () => {
    console.log("requesting data from DB");
    

    
    // calling the Database for a list of all trained on stocks
    const responseDB = await fetch(
        `/db/stocklist?query=${encodeURIComponent(query.value)}`   
    );
    if (!responseDB.ok) {
            throw new Error(`HTTP error: ${responseDB.status}`);
        }    
    stocks.value = await responseDB.json();
    
});
    /**
     * update DB search based on query in search bar
     */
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
<div class="stockSearchBar">
  <input class="stockSearchBar" v-model="query" placeholder="Search.." v-on:keyup.enter="searchDB">
<button class="stockSearchButton" v-on:click="searchDB"></button>
</div>
<div>


    <ul>
        <li v-for="stock in stocks"">
            <a class="stockLink" :href="'/models?stock=' + stock.ticker +'&dir=' + dir"> 
                {{ stock.company_name }}
            
            <img class="icon" :src="'https://logoapi.sh/ticker/' + stock.ticker + '.svg'"></img></a>
        </li>
    </ul>
    <a v-if="query != '' && Object.keys(stocks).length==0" :href="'stock/'+query"> try ticker "{{ query }}"</a>
</div>
</template>