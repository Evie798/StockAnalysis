<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router';
import BurgerMenu from '../components/BurgerMenu.vue'

// get Data to pass on
const route = useRoute();
const ticker = route.query.stock;
const dir = route.query.dir;

// decide on forwarding path using dir value
const path = (dir === 'eval' ? '/eval/?ticker=' + ticker + '&model=' : '/stock/' + ticker +'?model=');

// get models from DB
const models = ref(null);
onMounted(async () => {
    console.log("requesting data from DB"); // call DB
    
    // calling the Database for a list of all models
    const responseDB = await fetch(
        `/db/models`
    );
    if (!responseDB.ok) {
            throw new Error(`HTTP error: ${responseDB.status}`);
        }    
    models.value = await responseDB.json();
    
});
    





</script>
<template>
<BurgerMenu/>
<h1>Chose a Model to use</h1>
<div v-if="models" class="modelContainer">
    <ul>
        <li v-for="model in models">
            <div class="modelCard">
                <h3>{{ model.name }}</h3>
                <p>{{ model.info }}</p>
            <a v-if="!model.decider" :href="path+model.query"> 
                use 
            </a>
            <a v-else :href="path+model.query+'&dec='+model.decider"> use</a>
            </div>
        </li>
    </ul>
</div>

    
</template>