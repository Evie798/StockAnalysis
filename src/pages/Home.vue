<script setup>
import { ref, onMounted } from 'vue'
import BurgerMenu from '../components/BurgerMenu.vue'






</script>
<template>
<div class="homeMain">
    <img class="homeImage" src="../assets/stockIntro.jpg" alt="Stock market introduction">

    <div class="homeMenu">
      <BurgerMenu />
    </div>
  </div>
<div class="homeContent">
<h1>StockAnalyser, a tool for your Investing needs.</h1>
<p>
    Stockanalyser provides a simple tool to predict future stock developments from your Browser. Without sketchy stuff.
</p>
<p> We provide AI analysis along with the good old traditional indicators for both the present and the future.</p>
<h2> What we do</h2>
<p> a variety of AI models are made and regularly trained on recent stock data to ensure the best quality of predictions.</p>
<h2> How to use it?</h2>
<p> It is quite simple! Just head over to <a class="standardLink" :href="'/stocks/'"> stocks </a> chose a stock, a model and let the prediction run.</p>
</div>

    
</template>