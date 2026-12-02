<script setup>
import { ref, onMounted } from 'vue'
import BurgerMenu from "../components/BurgerMenu.vue"

const message = ref('About us')

const stocks = ref([
    { name: 'Apple', ticker: 'AAPL' },
    { name: 'Google', ticker: 'GOOG' },
    { name: 'Tesla', ticker: 'TSLA' }
])

const selectedStock = new URLSearchParams(
    window.location.search
).get('stock')

const stockData = ref(null)

onMounted(async () => {
    if (!selectedStock) return

    const response = await fetch(
        `/api/stock?stock=${encodeURIComponent(selectedStock)}`
    )

    stockData.value = await response.json()
})
</script>

<template>
    <BurgerMenu></BurgerMenu>
    <h1>{{ message }}</h1>

</template>