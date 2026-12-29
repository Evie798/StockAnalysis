<script setup>
import { ref } from 'vue'
const displayNav = ref(false);
const displayNavbar = () => {displayNav.value=!displayNav.value};
</script>

<template>    
    <button class="burger" v-on:click="displayNavbar()">
        <img class="burger" src="../assets/burger.svg">
    </button>
<div v-if="displayNav" class="topnav">
  <a class="topnavElem" v-bind:href="'/'">Home</a>
  <a class="topnavElem" v-bind:href="'/stocks/'">Prediction</a>
  <a class="topnavElem" v-bind:href="'/stocks/?dir=eval'">Evaluation</a>
</div>
</template>