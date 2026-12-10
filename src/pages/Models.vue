<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router';
import BurgerMenu from '../components/BurgerMenu.vue'


const route = useRoute();
const ticker = route.query.stock;
const models = ref(null);
onMounted(async () => {
    console.log("requesting data from DB"); // call regular stock data
    

    
    // calling the Database for a list of all trained on stocks
    const responseDB = await fetch(
        `/db/models}`
        
    );
    if (!responseDB.ok) {
            throw new Error(`HTTP error: ${responseDB.status}`);
        }    
    models.value = await responseDB.json();
    
});
    





</script>
<template>
<BurgerMenu/>
<div v-if="models">
    <ul>
        <li v-for="model in models"">
            <a  :href="'/stock/' + stock.ticker +'?model='+model"> 
                {{ model.name }} 
            </a>
        </li>
    </ul>
</div>

    
</template>