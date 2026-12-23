<script setup>
const emit = defineEmits(['toggle'])
</script>
<template>
<div class="sidenav">
        <button v-on:click="emit('toggle', 'showHistory')">
    <a>Current Prices</a>
        </button>
        <button v-on:click="emit('toggle', 'showPred')">
    <a>Future Prices</a>
        </button>
        <button v-on:click="emit('toggle', 'showRanges')">
    <a>Price Ranges</a>
        </button>
        <button v-on:click="emit('toggle', 'showEMA12')">
    <a>EMA12 chart</a>
        </button>
    </div>
</template>    