
<script setup>
import { computed } from 'vue';
import { Line } from 'vue-chartjs';

import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  LineElement,
  PointElement,
  CategoryScale,
  LinearScale
} from 'chart.js';

ChartJS.register(
  Title,
  Tooltip,
  Legend,
  LineElement,
  PointElement,
  CategoryScale,
  LinearScale
);

const props = defineProps({
  data: {
    type: Array,
    required: true
  },
  ticker: {
    type: String,
    required: true
  }
});

const chartData = computed(() => ({
  labels: props.data.map(item => item.date),
  datasets: [
    {
      label: `${props.ticker} Closing Price`,
      data: props.data.map(item => item.close),
      borderColor: 'rgb(75, 192, 192)',
      backgroundColor: 'rgba(75, 192, 192, 0.2)',
      tension: 0.2
    }
  ]
}));

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: true
    },
    title: {
      display: true,
      text: 'Stock Price History'
    }
  },
  scales: {
    y: {
      beginAtZero: false
    }
  }
};
</script>

<template>
  <div style="height: 400px;">
    <Line
      :data="chartData"
      :options="chartOptions"
    />
  </div>
</template>
