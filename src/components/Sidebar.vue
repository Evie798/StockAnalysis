<script setup>
const emit = defineEmits(['toggle'])
</script>
<template>
<div class="sidenav">
        <button v-on:click="emit('toggle', 'showHistory')">
    <a class="stockLink">Current Prices</a>
        </button>
        <button v-on:click="emit('toggle', 'showPred')">
    <a class="stockLink">Future Prices</a>
        </button>
        <button v-on:click="emit('toggle', 'showRanges')">
    <a class="stockLink">Price Ranges</a>
        </button>
        <button v-on:click="emit('toggle', 'showEMA12')">
    <a class="stockLink">EMA12 chart</a>
        </button>
    </div>
</template>    